#!/usr/bin/env python3
"""
Valida a lista-mestra de URLs contra um servidor (Apache local, homologação ou produção).

Uso:
    python3 -I tools/check-urls.py <base-url> <lista.tsv> [relatorio.tsv]

Num servidor de verdade, limite o ritmo com CHECK_RPS (requisições por segundo, somando
todas as threads), ex.: CHECK_RPS=2 python3 -I tools/check-urls.py https://hml.exemplo ...

Ex.: python3 -I tools/check-urls.py http://127.0.0.1:8099 tools/generated/url-checks.tsv

Segue até 3 redirects. Regras:
    200      → primeira resposta 200
    301>200  → exatamente um 301/308 e depois 200
    410      → 410 (ou 403: .php bloqueado antes do rewrite)
    any      → final 200 ou 410, com no máximo um redirect (redirect externo conta como final)
"""
import concurrent.futures as cf
import http.client
import os
import sys
import threading
import time
from urllib.parse import quote, urljoin, urlsplit


_local = threading.local()
RPS = float(os.environ.get('CHECK_RPS') or 0)
_pace_lock = threading.Lock()
_next_slot = [0.0]
_done = [0]


def pace():
    """Limita o total de requisições por segundo (todas as threads juntas)."""
    if not RPS:
        return
    with _pace_lock:
        now = time.monotonic()
        slot = max(now, _next_slot[0])
        _next_slot[0] = slot + 1 / RPS
    time.sleep(max(0, slot - now))


def request(u, target):
    """HEAD com conexão persistente por thread (evita esgotar portas locais)."""
    conns = getattr(_local, 'conns', None)
    if conns is None:
        conns = _local.conns = {}
    key = (u.scheme, u.netloc)
    for attempt in range(3):
        conn = conns.get(key)
        if conn is None:
            cls = http.client.HTTPSConnection if u.scheme == 'https' else http.client.HTTPConnection
            conn = conns[key] = cls(u.netloc, timeout=20)
        try:
            pace()
            conn.request('HEAD', target, headers={'User-Agent': 'tecnocracia-url-check'})
            r = conn.getresponse()
            r.read()
            return r.status, r.getheader('Location')
        except (http.client.HTTPException, OSError):
            conn.close()
            conns.pop(key, None)
            if attempt == 2:
                raise
            time.sleep(0.5 * (attempt + 1))


def fetch(base, path):
    chain = []
    url = urljoin(base, path)
    host = urlsplit(base).netloc
    for _ in range(4):
        u = urlsplit(url)
        if u.netloc != host:
            chain.append(('ext', url))
            return chain
        target = quote(u.path or '/', safe="/%:@!$&'()*+,;=-._~") + (f'?{quote(u.query, safe="=&%+")}' if u.query else '')
        status, loc = request(u, target)
        chain.append((status, url))
        if status in (301, 302, 307, 308) and loc:
            url = urljoin(url, loc)
            continue
        return chain
    return chain


def verdict(exp, chain):
    codes = [c for c, _ in chain]
    final = codes[-1]
    hops = len(codes) - 1
    if exp == '200':
        return codes == [200]
    if exp == '301>200':
        return codes[0] in (301, 308) and len(codes) == 2 and codes[1] in (200, 'ext')
    if exp == '410':
        return codes in ([410], [403])
    return final in (200, 403, 410, 'ext') and hops <= 1


def main(base, listfile, report=None):
    rows = [l.rstrip('\n').split('\t') for l in open(listfile, encoding='utf-8') if l.strip()]
    bad = []
    with cf.ThreadPoolExecutor(min(8, max(2, int(RPS))) if RPS else 8) as ex:
        futs = {ex.submit(fetch, base, r[0]): r for r in rows}
        for f in cf.as_completed(futs):
            path, exp, origin = futs[f]
            _done[0] += 1
            if RPS and _done[0] % 500 == 0:
                print(f'  … {_done[0]}/{len(rows)} ({len(bad)} falhas até agora)', flush=True)
            try:
                chain = f.result()
            except Exception as err:      # noqa: BLE001
                chain = [(f'ERRO {err}', path)]
            if not verdict(exp, chain):
                bad.append((origin, path, exp, ' → '.join(f'{c} {urlsplit(u).path}' for c, u in chain)))
    bad.sort()
    by_origin = {}
    for b in bad:
        by_origin[b[0]] = by_origin.get(b[0], 0) + 1
    print(f'{len(rows)} URLs testadas, {len(bad)} falhas')
    for k, v in sorted(by_origin.items(), key=lambda x: -x[1]):
        print(f'  {v:5d}  {k}')
    if report:
        with open(report, 'w', encoding='utf-8') as o:
            for b in bad:
                o.write('\t'.join(b) + '\n')
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:4]))
