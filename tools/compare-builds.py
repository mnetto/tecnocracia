#!/usr/bin/env python3
"""Compara dois builds do Hugo página a página (validação da conversão HTML → Markdown).

Uso: python3 -I tools/compare-builds.py ANTES/ DEPOIS/ [--detail N]

Para cada URL do sitemap (que precisa ser idêntico nos dois), compara, dentro do corpo do post
(<div class="post-content">) ou, se não houver, do <main>:
  * texto visível normalizado (espaços colapsados; aspas, travessões e reticências tipográficas
    tratadas como os caracteres simples equivalentes);
  * a lista de links (href) e de imagens (src e srcset);
  * a contagem de parágrafos, títulos, listas, itens, citações, tabelas e figuras.
Também compara <title> e meta description de cada página.
"""
import os
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template"}
COUNT = ["p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "blockquote", "table",
         "figure", "img", "a", "br", "strong", "em", "iframe", "object"]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}


def norm_text(s):
    s = s.replace("\xa0", " ")
    for a, b in (("“", '"'), ("”", '"'), ("„", '"'), ("‘", "'"), ("’", "'"), ("…", "..."),
                 ("–", "-"), ("—", "-")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


class Extract(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0          # dentro da região comparada
        self.region = None      # "content" ou "main"
        self.stack = []
        self.text, self.links, self.imgs = [], [], []
        self.counts = {k: 0 for k in COUNT}
        self.skip = 0
        self.title, self.desc = "", ""
        self.in_title = False
        self.main_parts = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content", "")
        cls = (a.get("class") or "").split()
        if self.depth == 0 and tag == "div" and "post-content" in cls:
            self.depth = 1
            self.region = "content"
            return
        if self.depth:
            if tag not in VOID:
                self.depth += 1
            if tag in SKIP:
                self.skip += 1
            if tag in self.counts:
                self.counts[tag] += 1
            if tag == "a" and a.get("href") is not None:
                self.links.append(a["href"])
            if tag == "img":
                self.imgs.append(a.get("src", ""))
                if a.get("srcset"):
                    self.imgs.append("srcset:" + re.sub(r"\s+", " ", a["srcset"]).strip())
            if tag in ("p", "li", "h2", "h3", "h4", "br", "div", "figure", "blockquote", "td"):
                self.text.append(" ")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if self.depth and tag not in VOID:
            if tag in SKIP and self.skip:
                self.skip -= 1
            self.depth -= 1
            if tag in ("p", "li", "h2", "h3", "h4", "div", "figure", "blockquote", "td"):
                self.text.append(" ")

    def handle_data(self, d):
        if self.in_title:
            self.title += d
        if self.depth and not self.skip:
            self.text.append(d)


def extract(path):
    e = Extract()
    e.feed(open(path, encoding="utf-8").read())
    return {"text": norm_text("".join(e.text)), "links": e.links, "imgs": e.imgs,
            "counts": e.counts, "title": norm_text(e.title), "desc": norm_text(e.desc),
            "has_content": e.region == "content"}


def sitemap_urls(root):
    s = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>([^<]+)</loc>", s)


def url_to_file(root, url):
    path = re.sub(r"^https?://[^/]+", "", url)
    if path.endswith("/"):
        path += "index.html"
    return os.path.join(root, path.lstrip("/"))


def first_diff(a, b, ctx=60):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return "antes: …%s…\n      depois: …%s…" % (a[max(0, i - 20):i + ctx], b[max(0, i - 20):i + ctx])


def main():
    before, after = sys.argv[1], sys.argv[2]
    detail = int(sys.argv[sys.argv.index("--detail") + 1]) if "--detail" in sys.argv else 20
    ua, ub = sitemap_urls(before), sitemap_urls(after)
    if "--all" in sys.argv:  # também as páginas fora do sitemap (tags com noindex, paginação...)
        extra = sorted("https://tecnocracia.com.br/" + os.path.relpath(os.path.dirname(os.path.join(d, f)), before).replace(".", "").lstrip("/") + "/"
                       for d, _, fs in os.walk(before) for f in fs
                       if f == "index.html" and "/wp-content/" not in d and "/pagefind" not in d)
        extra = [u.replace("//", "/").replace("https:/", "https://") for u in extra]
        ua = ua + [u for u in extra if u not in set(ua)]
        ub = ua
    print("sitemap: %d URLs antes, %d depois, %s" % (len(ua), len(ub),
          "IDÊNTICOS" if ua == ub else "DIFERENTES"))
    if ua != ub:
        print("  só antes:", sorted(set(ua) - set(ub))[:20])
        print("  só depois:", sorted(set(ub) - set(ua))[:20])
    stats = {"pages": 0, "with_content": 0, "text": 0, "links": 0, "imgs": 0, "counts": 0,
             "title": 0, "desc": 0}
    count_diffs = {}
    shown = 0
    report = []
    for url in ua:
        fa, fb = url_to_file(before, url), url_to_file(after, url)
        if not (os.path.exists(fa) and os.path.exists(fb)):
            report.append("SEM ARQUIVO: " + url)
            continue
        A, B = extract(fa), extract(fb)
        stats["pages"] += 1
        stats["with_content"] += A["has_content"]
        diffs = []
        if A["text"] != B["text"]:
            stats["text"] += 1
            diffs.append("texto: " + first_diff(A["text"], B["text"]))
        if A["links"] != B["links"]:
            stats["links"] += 1
            sa, sb = A["links"], B["links"]
            diffs.append("links: só antes %s | só depois %s | ordem/qtd %d→%d" % (
                [x for x in sa if x not in sb][:5], [x for x in sb if x not in sa][:5], len(sa), len(sb)))
        if A["imgs"] != B["imgs"]:
            stats["imgs"] += 1
            diffs.append("imagens: %d→%d" % (len(A["imgs"]), len(B["imgs"])))
        cd = {k: (A["counts"][k], B["counts"][k]) for k in COUNT if A["counts"][k] != B["counts"][k]}
        if cd:
            stats["counts"] += 1
            for k, (x, y) in cd.items():
                count_diffs.setdefault(k, []).append((url, x, y))
            diffs.append("contagens: " + ", ".join("%s %d→%d" % (k, x, y) for k, (x, y) in cd.items()))
        if A["title"] != B["title"]:
            stats["title"] += 1
            diffs.append("title: %r → %r" % (A["title"], B["title"]))
        if A["desc"] != B["desc"]:
            stats["desc"] += 1
            diffs.append("description: " + first_diff(A["desc"], B["desc"], 40))
        if diffs:
            report.append(url + "\n    " + "\n    ".join(diffs))
    print("páginas comparadas: %(pages)d (com post-content: %(with_content)d)" % stats)
    print("com diferença → texto: %(text)d · links: %(links)d · imagens: %(imgs)d · "
          "contagens: %(counts)d · title: %(title)d · description: %(desc)d" % stats)
    for k, v in sorted(count_diffs.items()):
        print("  %s: %d páginas (ex.: %s)" % (k, len(v), "; ".join("%s %d→%d" % (u.split('/')[-2], x, y) for u, x, y in v[:3])))
    print()
    for r in report[:detail]:
        print(r)
    if len(report) > detail:
        print("… mais %d páginas com diferença" % (len(report) - detail))


if __name__ == "__main__":
    main()
