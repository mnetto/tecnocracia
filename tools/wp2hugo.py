#!/usr/bin/env python3
"""
Converte o export JSON do WordPress (tools/wp-export.php) em conteúdo Hugo.

Uso:
    python3 -I tools/wp2hugo.py <export.json> <raiz-do-site-hugo>

Gera:
    content/posts/<slug>.html          posts antigos (HTML preservado, front matter YAML;
                                       depois convertidos para .md por tools/html2md.py)
    content/pages/<slug>.html          páginas
    content/categories/<slug>/_index.md  título e descrição de cada categoria
    data/comments/<wp_id>.json         comentários arquivados (e menções)
    data/menus.json                    menus do WordPress
    static/.htaccess                   tools/htaccess.base + regras 301 geradas
    tools/generated/expected-urls.txt  URLs que o site novo precisa responder com 200

Sem dependências fora da biblioteca padrão. As strings do front matter saem como
JSON, que também é YAML válido.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from datetime import datetime

HOST_RX = r'(?:https?:)?//(?:www\.)?tecnocracia\.com\.br'
COMMENTS_SINCE_NOTE = 'Posts importados do WordPress têm comments: false (Giscus só em posts novos).'


def q(v):
    """Valor escalar para YAML (string JSON é YAML válido)."""
    return json.dumps(v, ensure_ascii=False)


def iso(local, gmt):
    """Data local do WP + GMT → ISO 8601 com o offset correto da época (horário de verão)."""
    dl = datetime.strptime(local, '%Y-%m-%d %H:%M:%S')
    if not gmt or gmt.startswith('0000'):
        return dl.strftime('%Y-%m-%dT%H:%M:%S-03:00')
    dg = datetime.strptime(gmt, '%Y-%m-%d %H:%M:%S')
    mins = round((dl - dg).total_seconds() / 60)
    sign = '+' if mins >= 0 else '-'
    mins = abs(mins)
    return dl.strftime('%Y-%m-%dT%H:%M:%S') + f'{sign}{mins // 60:02d}:{mins % 60:02d}'


def plain(html, limit=None):
    txt = re.sub(r'<[^>]+>', ' ', html.replace('\u00ad', ''))
    txt = re.sub(r'\[[^\]]*\]', ' ', txt)
    txt = (txt.replace('&nbsp;', ' ').replace('&#8220;', '“').replace('&#8221;', '”')
              .replace('&#8216;', '‘').replace('&#8217;', '’').replace('&#8211;', '–')
              .replace('&#8212;', '—').replace('&#8230;', '…').replace('&amp;', '&')
              .replace('&quot;', '"').replace('&#039;', "'").replace('&lt;', '<').replace('&gt;', '>'))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if limit and len(txt) > limit:
        cut = txt[:limit].rsplit(' ', 1)[0]
        txt = cut.rstrip(',;:.') + '…'
    return txt


EMAIL_RX = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')


def mask_emails(html):
    """Comentários vão para um repositório público: e-mails digitados pelos leitores saem."""
    html = re.sub(r'<a\b[^>]*href=["\']mailto:[^"\']*["\'][^>]*>(.*?)</a>', r'\1', html, flags=re.S | re.I)
    return EMAIL_RX.sub('[e-mail removido]', html)


def tag_name(raw):
    """Nome de tag limpo: corrige o NBSP com mojibake ("Â\xa0") e espaços sobrando."""
    n = raw.replace('\u00c2\u00a0', ' ').replace('\u00a0', ' ').replace('\u00ad', '')
    n = re.sub(r'\s+', ' ', n).strip(' -')
    return n


def hugo_tag_paths(names):
    """Pergunta ao próprio Hugo qual slug ele gera para cada nome de tag.

    Monta um site temporário com um post por nome e lê os diretórios gerados.
    Usa a mesma regra do site (removePathAccents = true).
    """
    tmp = tempfile.mkdtemp(prefix='tagmap-')
    try:
        os.makedirs(f'{tmp}/content/p')
        os.makedirs(f'{tmp}/layouts')
        with open(f'{tmp}/hugo.toml', 'w') as f:
            f.write('baseURL = "https://x/"\nremovePathAccents = true\ncapitalizeListTitles = false\n'
                    'disableKinds = ["home", "section", "taxonomy", "rss", "sitemap", "404"]\n'
                    '[taxonomies]\ntag = "tags"\n[permalinks.term]\ntags = "/tag/:slug/"\n')
        with open(f'{tmp}/layouts/term.html', 'w') as f:
            f.write('{{ .Title }}')
        with open(f'{tmp}/layouts/single.html', 'w') as f:
            f.write('')
        for i, n in enumerate(names):
            with open(f'{tmp}/content/p/{i}.md', 'w', encoding='utf-8') as f:
                f.write(f'---\ntitle: x\ntags: [{q(n)}]\n---\n')
        subprocess.run(['hugo', '-s', tmp, '--quiet', '-d', f'{tmp}/public'], check=True,
                       capture_output=True)
        out = {}
        base = f'{tmp}/public/tag'
        for dirpath, _, files in os.walk(base):
            if 'index.html' in files:
                with open(os.path.join(dirpath, 'index.html'), encoding='utf-8') as f:
                    out[f.read().strip()] = os.path.relpath(dirpath, base)
        # O Hugo agrupa nomes que geram o mesmo slug (ex.: "Grátis" e "gratis");
        # o título do termo fica com um só. Os demais são consultados um a um.
        folded = {n: out.get(n) for n in names}
        for n in [n for n, d in folded.items() if d is None]:
            if len(names) == 1:
                raise RuntimeError(f'Hugo não gerou página para a tag {n!r}')
            folded[n] = hugo_tag_paths([n])[n]
        return folded
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Converter:
    def __init__(self, export, root):
        self.e = export
        self.root = root
        self.posts = export['posts']
        self.by_id = {p['id']: p for p in self.posts}
        self.slugs = {p['slug'] for p in self.posts}
        self.redirects = []      # (regra, comentário)
        self.expected = set()
        self.warnings = []

    # ---------- utilidades ----------
    def path(self, *parts):
        p = os.path.join(self.root, *parts)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        return p

    def write(self, rel, text):
        with open(self.path(rel), 'w', encoding='utf-8') as f:
            f.write(text)

    # ---------- conteúdo ----------
    def fix_internal_url(self, url):
        """Recebe um caminho do próprio site e devolve o caminho novo, sem redirect."""
        path, _, frag = url.partition('#')
        frag = '#' + frag if frag else ''
        m = re.match(r'^/arquivos/([^/?]+)/?$', path)
        if m and m.group(1) in self.slugs:
            return f'/{m.group(1)}/' + frag
        m = re.match(r'^/get/([^/?]+)$', path)
        if m:
            return '/wp-content/uploads/downloads/2013/08/' + m.group(1) + frag
        m = re.match(r'^/\?p=(\d+)$', path)
        if m and int(m.group(1)) in self.by_id:
            return f'/{self.by_id[int(m.group(1))]["slug"]}/' + frag
        m = re.match(r'^/\d+/([^/]+)/?$', path)
        if m and m.group(1) in self.slugs:
            return f'/{m.group(1)}/' + frag
        m = re.match(r'^/palavra-chave/([^/]+)/?$', path)     # base antiga de tag
        if m:
            return f'/tag/{m.group(1)}/' + frag
        if path.startswith('/wp-content/uploads/') and not os.path.exists(os.path.join(self.root, 'static', path.lstrip('/'))):
            # nomes de arquivo com mojibake no conteúdo ("í\xa0s" no lugar de "às")
            alt = path.replace('\u00ed\u00a0', '\u00e0')
            if os.path.exists(os.path.join(self.root, 'static', alt.lstrip('/'))):
                return alt + frag
            self.warnings.append(f'mídia inexistente: {path}')
        m = re.match(r'^/shopping(/.*)?$', path)
        if m:
            return 'https://garimpamos.com.br' + (m.group(1) or '/') + frag
        if re.match(r'^/[^/.]+$', path) and path[1:] in self.slugs:
            return path + '/' + frag
        return path + frag

    def rewrite_tag(self, tag):
        """Dentro de uma tag HTML: links absolutos do próprio site → relativos e corrigidos."""
        def repl(m):
            return self.fix_internal_url(m.group(1) or '/')
        # Sem \s no lugar de espaço: \s pega o NBSP de nomes de arquivo com mojibake.
        return re.sub(HOST_RX + r'(/[^"\'\t\n\r ,<>]*)?', repl, tag)

    def clean_html(self, html):
        # Hífen invisível (U+00AD) herdado de conversões antigas ("disponí\u00advel").
        html = html.replace('\u00ad', '').replace('&shy;', '')
        # Shortcode [tags]…[/tags] do plugin antigo: as tags já estão na taxonomia.
        html = re.sub(r'<p>\s*\[tags\].*?\[/tags\]\s*</p>\s*', '', html, flags=re.S)
        html = re.sub(r'\[tags\].*?\[/tags\]', '', html, flags=re.S)
        # Comentários de bloco do Gutenberg e marcadores antigos.
        html = re.sub(r'<!--\s*/?wp:.*?-->\s*', '', html, flags=re.S)
        html = re.sub(r'<!--(cforms|more|noteaser|nextpage)-->', '', html)
        # Links do próprio site, só dentro das tags (o texto visível não muda).
        html = re.sub(r'<[a-zA-Z][^>]*>', lambda m: self.rewrite_tag(m.group(0)), html)
        return html.strip() + '\n'

    # ---------- posts e páginas ----------
    def convert_posts(self):
        cats = {t['slug'] for t in self.e['terms'] if t['taxonomy'] == 'category'}
        for p in self.posts:
            is_post = p['type'] == 'post'
            html = self.clean_html(p['content_html'])
            if p['slug'] == 'contato':
                html = self.contact_page(html)

            desc = (p['seo_desc'] or '').strip() or plain(p['excerpt']) or plain(p['content_html'], 155)
            fm = ['---',
                  f'title: {q(plain(p["title_rendered"]))}',
                  f'slug: {q(p["slug"])}',
                  f'date: {iso(p["date"], p["date_gmt"])}',
                  f'lastmod: {iso(p["modified"], p["modified_gmt"])}']
            if not is_post:
                fm.append(f'url: {q("/" + p["slug"] + "/")}')
            if p['seo_title'] and '%%' not in p['seo_title']:
                fm.append(f'seoTitle: {q(p["seo_title"].strip())}')
            elif p['seo_title']:
                self.warnings.append(f'seoTitle com variáveis do Yoast ignorado: {p["slug"]}')
            fm.append(f'description: {q(desc)}')
            cs = [c for c in p['categories'] if c in cats and c != 'sem-categoria']
            if is_post or cs:
                fm.append('categories: ' + q(cs))
            names = []
            for t in p['tags']:
                n = tag_name(t['name'])
                if n and n not in names:
                    names.append(n)
            if is_post or names:
                fm.append('tags: ' + q(names))
            if p['thumbnail'] and p['thumbnail']['url']:
                img = re.sub(r'^' + HOST_RX, '', p['thumbnail']['url'])
                fm.append(f'image: {q(img)}')
                th = p['thumbnail']
                if th.get('width') and th.get('height'):
                    fm.append(f'imageWidth: {th["width"]}')
                    fm.append(f'imageHeight: {th["height"]}')
                if th.get('srcset'):
                    fm.append(f'imageSrcset: {q(re.sub(HOST_RX, "", th["srcset"]))}')
                if th.get('alt'):
                    fm.append(f'imageAlt: {q(th["alt"])}')
            fm.append(f'wpId: {p["id"]}')
            fm.append('comments: false')
            fm.append('---')
            section = 'posts' if is_post else 'pages'
            self.write(f'content/{section}/{p["slug"]}.html', '\n'.join(fm) + '\n' + html)
            self.expected.add(f'/{p["slug"]}/')

            # Redirects por post.
            key = 'p' if is_post else '(?:p|page_id)'
            self.redirects.append((f'RewriteCond %{{QUERY_STRING}} ^{key}={p["id"]}$\nRewriteRule ^$ /{p["slug"]}/? [R=301,L]', None))
            for old in p['old_slugs'] or []:
                if old and old != p['slug'] and old not in self.slugs:
                    self.redirects.append((f'RewriteRule ^(?:arquivos/|[0-9]+/)?{re.escape(old)}(?:/(?:feed|embed|amp|trackback))?/?$ /{p["slug"]}/ [R=301,L]', None))

    def contact_page(self, html):
        """Contato: só e-mail (decisão de 10/12/2026). Remove o formulário."""
        html = re.sub(r'<p>\s*\[contact-form-7[^\]]*\]\s*</p>\s*', '', html)
        html = html.replace('preencha o formulário abaixo corretamente', 'escreva para o e-mail abaixo')
        html = re.sub(r'<br\s*/?>\s*</p>', '</p>', html)
        return html.rstrip() + '\n<p class="contato-email"><a href="mailto:contato@tecnocracia.com.br">contato@tecnocracia.com.br</a></p>\n'

    # ---------- termos ----------
    def convert_terms(self):
        for t in self.e['terms']:
            if t['taxonomy'] != 'category' or t['count'] == 0:
                continue
            # slug explícito: o :slug do termo viria do título ("Segurança" → seguranca, não sec)
            fm = ['---', f'title: {q(t["name"])}', f'slug: {q(t["slug"])}']
            if t['description']:
                fm.append(f'description: {q(plain(t["description"]))}')
            fm.append('---')
            self.write(f'content/categories/{t["slug"]}/_index.md', '\n'.join(fm) + '\n')
            self.expected.add(f'/categoria/{t["slug"]}/')
            if t['slug'] not in self.slugs:
                # O WP adivinhava /eventos/ → categoria; mantém com 301.
                self.redirects.append((f'RewriteRule ^{re.escape(t["slug"])}/?$ /categoria/{t["slug"]}/ [R=301,L]', None))

        # Tags: o front matter usa o nome; o Hugo (removePathAccents) gera o slug.
        # Onde o slug do Hugo difere do slug do WordPress, sai um 301.
        wp_to_name = {}
        for p in self.posts:
            for t in p['tags']:
                n = tag_name(t['name'])
                if n:
                    wp_to_name.setdefault(t['slug'], n)
        name_to_slug = hugo_tag_paths(sorted(set(wp_to_name.values())))
        counts = {t['slug']: t['count'] for t in self.e['terms'] if t['taxonomy'] == 'post_tag'}
        groups = {}     # caminho gerado pelo Hugo → slugs do WP que caem nele
        for wp_slug, n in wp_to_name.items():
            groups.setdefault(name_to_slug[n], []).append(wp_slug)
        self.tag_url = {}
        for hugo_path, wp_slugs in sorted(groups.items()):
            decoded = [urllib.parse.unquote(w) for w in wp_slugs]
            if hugo_path in decoded:
                primary = wp_slugs[decoded.index(hugo_path)]
            else:
                # O Hugo geraria outro caminho (pontos, barras): fixa a URL do WP
                # com um _index.md do termo. Fica a tag mais usada.
                primary = max((w for w in wp_slugs if '%' not in w), key=lambda w: counts.get(w, 0))
                title = next(n for w, n in wp_to_name.items() if w == primary)
                self.write(f'content/tags/{hugo_path}/_index.md',
                           f'---\ntitle: {q(title)}\nurl: {q("/tag/" + primary + "/")}\n---\n')
            self.expected.add(f'/tag/{primary}/')
            for w in wp_slugs:
                self.tag_url[w] = f'/tag/{primary}/'
                if w != primary:
                    # O Apache compara o caminho já decodificado (bytes UTF-8).
                    pat = '\\xC2\\xA0'.join(re.escape(part) for part in w.lower().split('%c2%a0'))
                    self.redirects.append((f'RewriteRule ^tag/{pat}/?$ /tag/{primary}/ [R=301,L,NE]', None))
        name_to_url = {n: self.tag_url[w] for w, n in wp_to_name.items()}
        # Tags sem nenhum post publicado (count 0) também tinham URL: mandam para a tag equivalente, se houver.
        known = set(wp_to_name)
        for t in self.e['terms']:
            if t['taxonomy'] == 'post_tag' and t['slug'] not in known:
                n = tag_name(t['name'])
                target = name_to_url.get(n)
                if target:
                    self.redirects.append((f'RewriteRule ^tag/{re.escape(t["slug"])}/?$ {target} [R=301,L,NE]', None))

    # ---------- comentários ----------
    def convert_comments(self):
        per_post = {}
        for c in self.e['comments']:
            per_post.setdefault(c['post_id'], []).append(c)
        n = 0
        for pid, items in per_post.items():
            if pid not in self.by_id:
                continue
            comments, mentions = [], []
            for c in items:
                author = c['author'] if not EMAIL_RX.search(c['author']) else c['author'].split('@')[0]
                author = author.replace('\u00ad', '')
                d = {'id': c['id'], 'author': author, 'date': iso(c['date'], c['date_gmt'])}
                if c['url'] and not EMAIL_RX.search(c['url']) and 'mailto:' not in c['url']:
                    d['url'] = c['url']
                if c['type'] in ('pingback', 'trackback'):
                    mentions.append(d)
                else:
                    d['parent'] = c['parent']
                    d['source'] = 'facebook' if c['type'] == 'facebook' else 'wordpress'
                    d['html'] = mask_emails(self.clean_html(c['html']).strip())
                    comments.append(d)
            ids = {c['id'] for c in comments}
            for c in comments:      # resposta a comentário não exportado vira raiz
                if c['parent'] not in ids:
                    c['parent'] = 0
            self.write(f'data/comments/{pid}.json',
                       json.dumps({'comments': comments, 'mentions': mentions},
                                  ensure_ascii=False, indent=1) + '\n')
            n += 1
        return n

    # ---------- menus e anexos ----------
    def convert_menus(self):
        menus = {}
        for m in self.e['menus']:
            items = []
            for i in sorted(m['items'], key=lambda i: i['order']):
                url = i['url']
                if re.match(HOST_RX, url):
                    url = self.fix_internal_url(re.sub(HOST_RX, '', url) or '/')
                items.append({'title': plain(i['title']), 'url': url, 'id': i['id'], 'parent': i['parent']})
            menus[m['slug']] = items
        loc = self.e['site'].get('nav_menu_locations') or {}
        self.write('data/menus.json', json.dumps({'menus': menus, 'locations': loc}, ensure_ascii=False, indent=1) + '\n')

    def attachment_redirects(self):
        # Página de anexo do WP: /<slug-do-post>/<slug-do-anexo>/ → post-pai.
        for a in self.e['attachments']:
            par = self.by_id.get(a['parent'])
            if par and a['slug']:
                self.redirects.append((f'RewriteRule ^{re.escape(par["slug"])}/{re.escape(a["slug"])}/?$ /{par["slug"]}/ [R=301,L]', None))
            elif a['slug'] and a['slug'] not in self.slugs and a['url']:
                # Anexo sem post-pai: /<slug-do-anexo>/ → o próprio arquivo.
                path = re.sub(r'^' + HOST_RX, '', a['url'])
                self.redirects.append((f'RewriteRule ^{re.escape(a["slug"])}/?$ {path} [R=301,L]', None))

    def write_redirects(self):
        """Monta static/.htaccess: tools/htaccess.base + regras geradas no marcador."""
        rules, seen = [], set()
        for rule, _ in self.redirects:
            if rule not in seen:
                seen.add(rule)
                rules.extend('  ' + line for line in rule.split('\n'))
        base_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'htaccess.base')
        with open(base_path, encoding='utf-8') as f:
            base = f.read()
        marker = '# @@REDIRECTS@@'
        if marker not in base:
            raise RuntimeError('marcador # @@REDIRECTS@@ ausente em tools/htaccess.base')
        self.write('static/.htaccess', base.replace(marker, '\n'.join(rules)))
        return len(seen)

    def run(self):
        self.convert_posts()
        self.convert_terms()
        nc = self.convert_comments()
        self.convert_menus()
        self.attachment_redirects()
        nr = self.write_redirects()
        self.expected.add('/')
        self.write('tools/generated/expected-urls.txt', '\n'.join(sorted(self.expected)) + '\n')
        print(f'posts/páginas: {len(self.posts)}  arquivos de comentários: {nc}  redirects: {nr}  URLs esperadas: {len(self.expected)}')
        for w in self.warnings:
            print('aviso:', w)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding='utf-8') as f:
        data = json.load(f)
    Converter(data, sys.argv[2]).run()
