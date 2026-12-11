#!/usr/bin/env python3
"""
Extrai os links internos (href, src, srcset) do site gerado, no formato do check-urls.py.

Uso:
    python3 -I tools/internal-links.py <pasta-public> <saida.tsv>
"""
import html
import os
import re
import sys


def main(pub, out):
    links = set()
    for d, _, files in os.walk(pub):
        for f in files:
            if not f.endswith('.html'):
                continue
            t = open(os.path.join(d, f), encoding='utf-8', errors='replace').read()
            for m in re.finditer(r'(?:href|src)=["\'](/(?!/)[^"\']*)["\']', t):
                links.add(html.unescape(m.group(1)).split('#')[0])
            for m in re.finditer(r'srcset=["\']([^"\']+)["\']', t):
                for part in m.group(1).split(','):
                    u = part.strip().split(' ')[0]
                    if u.startswith('/') and not u.startswith('//'):
                        links.add(html.unescape(u))
    links.discard('')
    with open(out, 'w', encoding='utf-8') as o:
        o.writelines(f'{u}\tany\tlink interno\n' for u in sorted(links))
    print(f'{len(links)} links internos em {out}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
