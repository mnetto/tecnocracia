#!/usr/bin/env python3
"""
Monta a lista-mestra de URLs para validar o site novo (PLANO, Fase 4).

Uso:
    python3 -I tools/make-url-list.py <export.json> <saida.tsv> [urls-extras.txt ...]

Cada linha da saída: caminho<TAB>esperado<TAB>origem
    esperado = 200        responde 200 direto
               301>200    um único redirect para uma página 200
               410        removida de propósito (arquivos por data, endpoints do WP);
                          403 também vale (.php bloqueado antes do rewrite)
               any        só precisa não dar 404/5xx (URLs de log e Search Console)

Os arquivos extras são listas de caminhos ou URLs (logs, CSV do Search Console);
entram como "any", descartando caminhos de bots (.env, .git etc.).
"""
import csv
import json
import os
import re
import sys
from urllib.parse import urlsplit

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JUNK = re.compile(r'^/(\.|wp-content|wp-includes|wp-admin|wp-json|shopping|cgi-bin|vendor|node_modules)|'
                  r'\.(php|js|css|png|jpe?g|gif|webp|ico|svg|woff2?|env|bak|sql|zip|txt|yml|json|xml\.gz)$', re.I)
KEEP_QUERY = re.compile(r'^(p|page_id|s|q)=')


def main(export_path, out_path, extras):
    e = json.load(open(export_path, encoding='utf-8'))
    rows = {}

    def add(path, expect, origin):
        if path not in rows:
            rows[path] = (expect, origin)

    for u in open(os.path.join(SITE, 'tools/generated/expected-urls.txt'), encoding='utf-8'):
        if u.strip():
            add(u.strip(), '200', 'conteúdo')

    for p in e['posts']:
        s = p['slug']
        add(f'/?p={p["id"]}', '301>200', 'id')
        add(f'/{s}', '301>200', 'sem barra')
        add(f'/{s}/feed/', '301>200', 'feed do post')
        if p['type'] == 'post':
            add(f'/arquivos/{s}', '301>200', 'legado /arquivos/')
            add(f'/{p["id"]}/{s}/', '301>200', 'legado /ID/slug/')
        for old in p['old_slugs'] or []:
            if old and old != s:
                add(f'/{old}/', '301>200', 'slug antigo')
                add(f'/arquivos/{old}', '301>200', 'slug antigo em /arquivos/')

    by_id = {p['id']: p for p in e['posts']}
    n = 0
    for a in e['attachments']:
        par = by_id.get(a['parent'])
        if par and a['slug'] and n < 60:
            add(f'/{par["slug"]}/{a["slug"]}/', '301>200', 'página de anexo')
            n += 1

    for t in e['terms']:
        if t['taxonomy'] == 'post_tag' and t['count'] > 0:
            add(f'/tag/{t["slug"]}/', 'any', 'tag (slug WP)')
        if t['taxonomy'] == 'category' and t['count'] > 10:
            add(f'/categoria/{t["slug"]}/page/2/', '200', 'paginação de categoria')

    for path, exp in [
        ('/feed/', '200'), ('/comments/feed/', '301>200'), ('/categoria/sec/feed/', '200'),
        ('/page/2/', '200'), ('/page/30/', '200'),
        ('/2009/', '410'), ('/2009/05/', '410'), ('/2013/07/30/', '410'), ('/2009/page/2/', '410'),
        ('/author/admin/', '301>200'), ('/author/t3admin/', '301>200'),
        ('/get/Kit_res_17_aquecedor_solar.pdf', '301>200'),
        ('/wp-sitemap.xml', '301>200'), ('/wp-sitemap-posts-post-1.xml', '301>200'), ('/sitemap.xml', '200'),
        ('/wp-login.php', '410'), ('/xmlrpc.php', '410'), ('/wp-admin/', '410'), ('/wp-json/wp/v2/posts', '410'),
        ('/arquivos/', '301>200'), ('/rss/', '301>200'), ('/feed/atom/', '301>200'),
        ('/ads.txt', '200'), ('/favicon.ico', '200'),
    ]:
        add(path, exp, 'especial')

    for f in extras:
        for raw in open(f, encoding='utf-8', errors='replace'):
            raw = raw.strip()
            if f.endswith('.csv'):
                raw = next(csv.reader([raw]))[0] if raw else ''
            if not raw.startswith(('/', 'http')):
                continue
            parts = urlsplit(raw)
            path = parts.path or '/'
            if JUNK.search(path) and not path.startswith('/wp-content/uploads/'):
                continue
            if parts.query and KEEP_QUERY.match(parts.query):
                path = f'{path}?{parts.query}'
            add(path, 'any', os.path.basename(f))

    with open(out_path, 'w', encoding='utf-8') as o:
        for path, (exp, origin) in sorted(rows.items()):
            o.write(f'{path}\t{exp}\t{origin}\n')
    print(f'{len(rows)} URLs em {out_path}')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
