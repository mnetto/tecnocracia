#!/usr/bin/env python3
"""Converte os posts e páginas migrados do WordPress (content/**/*.html) para Markdown (.md).

Uso (na raiz do repositório):
    python3 -I tools/html2md.py               # converte tudo: grava X.md e apaga X.html
    python3 -I tools/html2md.py --dry-run     # só relata o que faria
    python3 -I tools/html2md.py --stdout ARQ  # mostra a conversão de um arquivo, sem gravar

Só biblioteca padrão. O front matter é copiado byte a byte; só o corpo muda.

Regras do corpo:
  * Vira Markdown o que o Markdown expressa sem perda: parágrafos, títulos (h2-h6), listas simples,
    citações, negrito, itálico, links (href + title), quebras de linha e código curto.
  * Fica como HTML embutido, copiado do original (o Goldmark aceita com unsafe = true): imagens
    (largura, altura, srcset, alinhamento), figuras com legenda, galerias, tabelas, vídeos e
    iframes, objetos Flash, scripts, e qualquer elemento com estilo, classe de alinhamento ou
    atributo que o Markdown perderia (ex.: <p style>, <h2 class="has-background">).
  * Elementos inline sem equivalente (span, u, small, del, cite, abbr...) ficam como tags HTML,
    com o conteúdo convertido.
  * Links com rel="nofollow" (ou "me") ficam em HTML para manter o rel. Os demais perdem
    target/rel (noopener, noreferrer, bookmark, external), que não mudam o destino.
  * O texto é escapado para nada mudar de sentido: caracteres de marcação, aspas, reticências e
    "--" (que o typographer do Goldmark trocaria), URLs e e-mails soltos (que o linkify
    transformaria em links novos) e "{{" (que o Hugo leria como shortcode).
  * Comentários HTML fora de blocos preservados são descartados (eram marcadores de anúncio do WP).
"""
import argparse
import glob
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}
# Elementos de bloco: abrem um novo bloco e fecham um <p> aberto.
BLOCK = {"address", "article", "aside", "blockquote", "center", "details", "dialog", "dd", "div",
         "dl", "dt", "fieldset", "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4",
         "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section", "table",
         "ul", "iframe", "object", "embed", "script", "style", "noscript", "video", "audio",
         "tbody", "thead", "tfoot", "tr", "td", "th", "caption"}
# Conteúdo "phrasing": dentro de um <p> não o fecha (o navegador também não).
PHRASING_BLOCK = {"iframe", "object", "embed", "script", "style", "noscript", "video", "audio"}
P_CLOSERS = BLOCK - PHRASING_BLOCK
P_SCOPE_STOP = {"table", "td", "th", "caption", "object", "button", "html", "template"}
VALID_TAG = re.compile(r"^[a-z][a-z0-9-]*$")
VALID_ATTR = re.compile(r"^[A-Za-z_:][A-Za-z0-9_.:-]*$")
# Caracteres que o Goldmark mantém no href; com qualquer outro ele codifica (%28, %27...), então o link fica em HTML.
URL_SAFE = re.compile(r"^[A-Za-z0-9\-._~:/?#\[\]@!$&*+,;=%]*$")
# Tags que, no início de uma linha, abrem um bloco HTML tipo 6 do CommonMark.
CM_TYPE6 = {"address", "article", "aside", "base", "basefont", "blockquote", "body", "caption",
            "center", "col", "colgroup", "dd", "details", "dialog", "dir", "div", "dl", "dt",
            "fieldset", "figcaption", "figure", "footer", "form", "frame", "frameset", "h1", "h2",
            "h3", "h4", "h5", "h6", "head", "header", "hr", "html", "iframe", "legend", "li",
            "link", "main", "menu", "menuitem", "nav", "noframes", "ol", "optgroup", "option", "p",
            "param", "search", "section", "summary", "table", "tbody", "td", "tfoot", "th",
            "thead", "title", "tr", "track", "ul"}
CM_TYPE1 = {"script", "pre", "style", "textarea"}


class Node:
    __slots__ = ("tag", "attrs", "children", "start", "start_end", "end", "parent")

    def __init__(self, tag, attrs, start, start_end, parent):
        self.tag, self.attrs, self.start, self.start_end = tag, attrs, start, start_end
        self.children, self.end, self.parent = [], None, parent

    def attr(self, name, default=None):
        for k, v in self.attrs:
            if k == name:
                return v if v is not None else ""
        return default

    def classes(self):
        return set((self.attr("class") or "").split())


class Text:
    __slots__ = ("data",)

    def __init__(self, data):
        self.data = data


class TreeBuilder(HTMLParser):
    """Árvore com as posições de cada elemento no texto original (para copiar o HTML como está)."""

    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.src = src
        self.lines = [0]
        for m in re.finditer("\n", src):
            self.lines.append(m.end())
        self.root = Node("#root", [], 0, 0, None)
        self.root.end = len(src)
        self.stack = [self.root]

    def abspos(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def close_to(self, idx, end):
        while len(self.stack) > idx:
            n = self.stack.pop()
            if n.end is None:
                n.end = end

    def find_open(self, tag, stops=()):
        for i in range(len(self.stack) - 1, 0, -1):
            t = self.stack[i].tag
            if t == tag:
                return i
            if t in stops:
                return None
        return None

    def handle_starttag(self, tag, attrs):
        pos = self.abspos()
        text = self.get_starttag_text() or ""
        if not VALID_TAG.match(tag):
            return  # ex.: "<fulano@exemplo.com>": o navegador não mostra nada
        if tag in P_CLOSERS:
            i = self.find_open("p", P_SCOPE_STOP)
            if i is not None:
                self.close_to(i, pos)
        if tag == "li":
            i = self.find_open("li", {"ul", "ol", "table"})
            if i is not None:
                self.close_to(i, pos)
        if tag in ("dt", "dd"):
            i = self.find_open("dt", {"dl", "table"})
            if i is None:
                i = self.find_open("dd", {"dl", "table"})
            if i is not None:
                self.close_to(i, pos)
        parent = self.stack[-1]
        n = Node(tag, attrs, pos, pos + len(text), parent)
        parent.children.append(n)
        if tag in VOID:
            n.end = n.start_end
        else:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        pos = self.abspos()
        text = self.get_starttag_text() or ""
        if not VALID_TAG.match(tag):
            return
        if tag in P_CLOSERS:
            i = self.find_open("p", P_SCOPE_STOP)
            if i is not None:
                self.close_to(i, pos)
        parent = self.stack[-1]
        n = Node(tag, attrs, pos, pos + len(text), parent)
        n.end = n.start_end
        parent.children.append(n)

    def handle_endtag(self, tag):
        pos = self.abspos()
        i = self.find_open(tag)
        if i is None:
            return  # fechamento solto: ignorado (o navegador também)
        end = self.src.find(">", pos) + 1
        self.close_to(i + 1, pos)
        n = self.stack.pop()
        n.end = end

    def handle_data(self, data):
        self.stack[-1].children.append(Text(data))

    def close(self):
        super().close()
        self.close_to(1, len(self.src))
        return self.root


# ---------------------------------------------------------------------------------------------
# Escape de texto

WS = re.compile(r"[ \t\r\n\f]+")


def protect_braces(s):
    """O Hugo só lê shortcodes em "{{<" e "{{%"."""
    return s.replace("{{<", "&#123;&#123;<").replace("{{%", "&#123;&#123;%")


def esc_text(s):
    """Texto puro → Markdown que renderiza exatamente o mesmo texto."""
    s = s.replace("\\", "\\\\")
    s = s.replace("&", "&amp;")  # entidades: ver unescape_safe abaixo
    s = s.replace("<", "&lt;")
    s = re.sub(r"([*`\[\]~|])", r"\\\1", s)
    # "_" só forma ênfase na borda de palavra
    s = re.sub(r"(?<![0-9A-Za-zÀ-ÿ])_|_(?![0-9A-Za-zÀ-ÿ])", r"\\_", s)
    # typographer: aspas, reticências, -- e << >>
    s = s.replace('"', '\\"').replace("'", "\\'")
    s = s.replace("...", "\\.\\.\\.")
    s = s.replace("--", "\\-\\-")
    s = s.replace(">>", "\\>\\>")
    # linkify: URLs, www. e e-mails soltos não podem virar link
    s = re.sub(r"(?i)\b(https?|ftp):(?=//)", lambda m: m.group(1) + "&#58;", s)
    s = re.sub(r"(?i)\bwww\.", "www&#46;", s)
    s = re.sub(r"(?<=[\w.+-])@(?=[\w-]+\.)", "&#64;", s)
    s = s.replace("\xa0", "&nbsp;")
    s = protect_braces(s)
    # "&amp;" desnecessário fica feio: só é preciso antes de algo com cara de entidade
    s = re.sub(r"&amp;(?!#?[0-9A-Za-z]+;)", "&", s)
    s = s.replace("&&#", "&amp;&#")
    return s


LINE_START = re.compile(r"^( {0,3})([#>+=-]|\d+[.)])")


def esc_line_start(line):
    m = LINE_START.match(line)
    if not m:
        return line
    tok = m.group(2)
    if tok[0].isdigit():
        return line[:m.start(2)] + tok[:-1] + "\\" + tok[-1] + line[m.end(2):]
    return line[:m.start(2)] + "\\" + line[m.start(2):]


# ---------------------------------------------------------------------------------------------
# Conversão


def starts_tag_line(s, skip_first=False):
    lines = s.split("\n")
    return any(l.startswith("<") for l in (lines[1:] if skip_first else lines))


class Raw(Exception):
    """O elemento não pode virar Markdown: copiar o HTML original."""


class Emph:
    def __init__(self, mark, tag, inner, raw_start):
        self.mark, self.tag, self.inner, self.raw_start = mark, tag, inner, raw_start


PUNCT = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~«»“”‘’…–—")


def is_ws(c):
    return c == "" or c.isspace()


def is_punct(c):
    return c in PUNCT


class Converter:
    def __init__(self, src):
        self.src = src
        self.stats = {"raw_blocks": 0, "md_blocks": 0, "raw_links": 0, "md_links": 0}

    def raw(self, n):
        return self.src[n.start:n.end]

    def start_tag(self, n):
        """Tag de abertura para HTML inline. O Goldmark só aceita tags bem formadas no meio do texto
        (o navegador tolera, ex.: title="a "b" c"), então a tag é remontada a partir dos atributos."""
        parts = ["<" + n.tag]
        for k, v in n.attrs:
            if not VALID_ATTR.match(k):
                continue
            if v is None:
                parts.append(k)
            else:
                v = v.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
                parts.append('%s="%s"' % (k, WS.sub(" ", v)))
        return protect_braces(" ".join(parts) + (" />" if n.tag in VOID else ">"))

    # ---- inline ----------------------------------------------------------------------------

    def inline_pieces(self, nodes):
        out = []
        for n in nodes:
            if isinstance(n, Text):
                out.append(esc_text(WS.sub(" ", n.data)))
                continue
            t = n.tag
            if t in BLOCK and t not in ("script",):
                raise Raw()
            if t == "br":
                if n.attrs:
                    out.append(self.start_tag(n) + "\n")
                else:
                    out.append("\\\n")
            elif t in ("strong", "b", "em", "i") and not n.attrs:
                inner = self.inline(n.children)
                mark = "**" if t in ("strong", "b") else "*"
                out.append(Emph(mark, t, inner, self.start_tag(n)))
            elif t == "a":
                out.append(self.link(n))
            elif t == "img" or t == "wbr" or t in VOID:
                out.append(self.start_tag(n))
            elif t == "code":
                # em HTML: <code> vizinhos viram crases coladas, que o Markdown junta
                out.append(protect_braces(WS.sub(" ", self.raw(n))))
            elif t == "script":
                out.append(protect_braces(WS.sub(" ", self.raw(n))))
            else:
                out.append(self.start_tag(n) + self.inline(n.children) + "</%s>" % t)
        return out

    def inline(self, nodes):
        pieces = self.inline_pieces(nodes)
        # resolve ênfases: usa ** / * só quando as regras de flanqueamento do CommonMark deixam
        strs = [p if isinstance(p, str) else None for p in pieces]
        out = ""
        for i, p in enumerate(pieces):
            if isinstance(p, str):
                out += p
                continue
            core = p.inner
            lead = core[:len(core) - len(core.lstrip(" "))]
            trail = core[len(core.rstrip(" ")):]
            core = core.strip(" ")
            if not core or core in ("\\\n",):
                out += p.inner
                continue
            nxt = ""
            for q in pieces[i + 1:]:
                s = q if isinstance(q, str) else (q.inner[:1] if q.inner else "")
                if s:
                    nxt = s[0]
                    break
            prev = (out + lead)[-1:] if (out + lead) else ""
            first, last = core[0], core[-1]
            nxt_c = nxt if not trail else " "
            ok_open = not is_ws(first) and (not is_punct(first) or is_ws(prev) or is_punct(prev))
            ok_close = not is_ws(last) and (not is_punct(last) or is_ws(nxt_c) or is_punct(nxt_c))
            ok = ok_open and ok_close and not core.endswith("\\\n") and not core.startswith("\\\n")
            if ok and p.mark == "*" and (core.startswith("*") or core.endswith("*")):
                ok = False
            if ok and p.mark == "**" and (core.startswith("*") or core.endswith("*")):
                ok = False
            if ok:
                out += lead + p.mark + core + p.mark + trail
            else:
                out += lead + "<%s>" % p.tag + core + "</%s>" % p.tag + trail
        return out

    def link(self, n):
        href = n.attr("href")
        rel = set((n.attr("rel") or "").split())
        allowed = {"href", "title", "target", "rel"}
        simple = (href is not None and href.strip() and all(k in allowed for k, _ in n.attrs)
                  and not (rel & {"nofollow", "me", "sponsored", "ugc"})
                  and not href.strip().lower().startswith("javascript:")
                  and not re.fullmatch(r"/{2,}|#?", href.strip())
                  and URL_SAFE.match(href.strip())
                  and all(VALID_ATTR.match(k) for k, _ in n.attrs))
        inner = self.inline(n.children)
        if not simple or not inner.strip() or "\\\n" in inner:
            self.stats["raw_links"] += 1
            return self.start_tag(n) + inner + "</a>"
        self.stats["md_links"] += 1
        url = href.strip()
        if re.search(r"[\s()<>]", url):
            url = "<" + url.replace(">", "%3E").replace("<", "%3C") + ">"
        title = n.attr("title")
        t = ""
        if title:
            t = ' "' + WS.sub(" ", title).replace("\\", "\\\\").replace('"', '\\"') + '"'
        return "[" + inner + "](" + protect_braces(url) + t + ")"

    def inline_block(self, nodes):
        """Conteúdo inline de um bloco: texto em linhas, sem <br> nas pontas."""
        s = self.inline(nodes)
        s = re.sub(r" *\\\n *", "\\\n", s)
        s = re.sub(r" *\n *", "\n", s)
        s = s.strip(" \n")
        # <br> no fim do bloco não aparece (número ímpar de "\" no fim = quebra, não "\\" escapado)
        while s.endswith("\\") and (len(s) - len(s.rstrip("\\"))) % 2 == 1:
            s = s[:-1].rstrip(" \n")
        while s.startswith("\\\n"):
            s = s[2:].lstrip(" ")
        lines = [esc_line_start(l) for l in s.split("\n")]
        return "\n".join(lines)

    # ---- blocos ----------------------------------------------------------------------------

    def raw_block(self, n):
        s = self.raw(n).strip()
        if n.tag == "p" and not s.lower().endswith("</p>"):
            s += "</p>"  # <p> fechado implicitamente pelo bloco seguinte
        if n.tag not in CM_TYPE1:
            s = re.sub(r"\n[ \t]*(?=\n)", "", s)  # linha em branco encerraria o bloco HTML
            s = re.sub(r"\n{2,}", "\n", s)
        if n.tag not in CM_TYPE6 and n.tag not in CM_TYPE1:
            # bloco HTML tipo 7: a 1ª linha precisa ter só a tag de abertura
            s = s[:n.start_end - n.start] + "\n" + s[n.start_end - n.start:].lstrip(" ")
        self.stats["raw_blocks"] += 1
        return protect_braces(s)

    def only_attrs(self, n, classes=(), extra=()):
        for k, v in n.attrs:
            if k == "class":
                if not set((v or "").split()) <= set(classes):
                    return False
            elif k not in extra:
                return False
        return True

    def block(self, n):
        t = n.tag
        try:
            if t == "p" and self.only_attrs(n, ("wp-block-paragraph", "para", "has-text-align-left")):
                s = self.inline_block(n.children)
                if not s.strip():
                    raise Raw()
                if starts_tag_line(s):
                    raise Raw()  # linha que começa com tag viraria bloco HTML / cortaria o <p>
                self.stats["md_blocks"] += 1
                return s
            if re.fullmatch(r"h[1-6]", t) and self.only_attrs(n, ("wp-block-heading",), ("id",)):
                s = self.inline_block(n.children).replace("\\\n", "<br>").replace("\n", " ")
                if not s.strip():
                    raise Raw()
                if s.startswith("\\") and LINE_START.match(s[1:]):
                    s = s[1:]  # o # do título já protege o início
                if s.endswith("#"):
                    s = s[:-1] + "\\#"
                hid = n.attr("id")
                if hid:
                    if not re.fullmatch(r"[A-Za-z][\w-]*", hid):
                        raise Raw()
                    s += " {#%s}" % hid
                self.stats["md_blocks"] += 1
                return "#" * int(t[1]) + " " + s
            if t in ("ul", "ol") and self.only_attrs(n, ("wp-block-list",), ("start",) if t == "ol" else ()):
                s = self.md_list(n)
                self.stats["md_blocks"] += 1
                return s
            if t == "blockquote" and self.only_attrs(
                    n, ("wp-block-quote", "is-layout-flow", "wp-block-quote-is-layout-flow")):
                s = self.blocks(n.children, loose_inline=True)
                if not s.strip():
                    raise Raw()
                self.stats["md_blocks"] += 1
                return "\n".join(("> " + l) if l else ">" for l in s.split("\n"))
            if t == "hr" and not n.attrs:
                self.stats["md_blocks"] += 1
                return "---"
        except Raw:
            pass
        return self.raw_block(n)

    def md_list(self, n):
        items = [c for c in n.children if isinstance(c, Node)]
        if not items or any(c.tag != "li" or c.attrs for c in items):
            raise Raw()
        if any(isinstance(c, Text) and c.data.strip() for c in n.children):
            raise Raw()
        has_p = [any(isinstance(x, Node) and x.tag == "p" for x in li.children) for li in items]
        loose = any(has_p)
        if loose and not all(has_p):
            raise Raw()
        start = int(n.attr("start") or 1) if n.tag == "ol" else 0
        out = []
        for k, li in enumerate(items):
            marker = "- " if n.tag == "ul" else "%d. " % (start + k)
            body = self.li_body(li, loose)
            if not body.strip():
                raise Raw()
            pad = " " * len(marker)
            lines = body.split("\n")
            text = marker + lines[0] + "".join("\n" + (pad + l if l else "") for l in lines[1:])
            out.append(text)
        return ("\n\n" if loose else "\n").join(out)

    def li_body(self, li, loose):
        parts, run = [], []

        def flush():
            if run:
                s = self.inline_block(run)
                if s.strip():
                    if starts_tag_line(s, skip_first=not loose):
                        raise Raw()
                    parts.append(s)
                run.clear()

        for c in li.children:
            if isinstance(c, Node) and c.tag in ("ul", "ol"):
                flush()
                if not self.only_attrs(c, ("wp-block-list",), ("start",)):
                    raise Raw()
                parts.append(self.md_list(c))
            elif isinstance(c, Node) and c.tag == "p":
                flush()
                if not self.only_attrs(c, ("wp-block-paragraph", "para")):
                    raise Raw()
                s = self.inline_block(c.children)
                if starts_tag_line(s):
                    raise Raw()
                parts.append(s)
            elif isinstance(c, Node) and c.tag in BLOCK:
                raise Raw()
            else:
                run.append(c)
        flush()
        if not parts:
            return ""
        if not loose and len(parts) > 1:
            # texto + sublista: lista compacta, sem linha em branco
            return "\n".join(parts)
        return "\n\n".join(parts)

    def sep(self, out, n):
        """Duas listas seguidas viram uma só em Markdown: separa com um comentário vazio."""
        prev = next((b for b in reversed(out) if b), "")
        if n.tag in ("ul", "ol") and re.match(r"(- |\d+\. )", prev):
            return ["<!-- -->"]
        return []

    def blocks(self, nodes, loose_inline=False):
        out, run = [], []

        def flush():
            if run:
                if not loose_inline and any(isinstance(x, Node) or x.data.strip() for x in run):
                    raise Raw()
                s = self.inline_block(run)
                if s.strip():
                    if starts_tag_line(s):
                        raise Raw()
                    out.append(s)
                run.clear()

        for c in nodes:
            if isinstance(c, Node) and c.tag in BLOCK:
                flush()
                out.extend(self.sep(out, c))
                out.append(self.block(c))
            else:
                run.append(c)
        flush()
        return "\n\n".join(b for b in out if b)

    def convert_body(self, body):
        root = TreeBuilder(body)
        root.feed(body)
        tree = root.close()
        out, run = [], []
        for c in tree.children:
            if isinstance(c, Node) and c.tag in BLOCK:
                if run:
                    out.append(self.loose_top(run))
                    run = []
                out.extend(self.sep(out, c))
                out.append(self.block(c))
            else:
                run.append(c)
        if run:
            out.append(self.loose_top(run))
        return "\n\n".join(b for b in out if b and b.strip()) + "\n"

    def loose_top(self, run):
        if not any(isinstance(x, Node) or x.data.strip() for x in run):
            return ""
        raise SystemExit("texto solto fora de bloco no nível de cima: não previsto")


def split_front_matter(text):
    if not text.startswith("---\n"):
        raise ValueError("sem front matter YAML")
    end = text.index("\n---\n", 4)
    return text[:end + 5], text[end + 5:]


def convert_file(path):
    text = open(path, encoding="utf-8").read()
    fm, body = split_front_matter(text)
    c = Converter(body)
    md = c.convert_body(body)
    return fm + "\n" + md, c.stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--stdout", metavar="ARQ")
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    if a.stdout:
        sys.stdout.write(convert_file(a.stdout)[0])
        return
    files = sorted(glob.glob(os.path.join(a.root, "content", "**", "*.html"), recursive=True))
    tot = {}
    for f in files:
        md, st = convert_file(f)
        for k, v in st.items():
            tot[k] = tot.get(k, 0) + v
        target = f[:-5] + ".md"
        if os.path.exists(target):
            raise SystemExit("já existe: " + target)
        if not a.dry_run:
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(md)
            os.remove(f)
    print("%d arquivos %s" % (len(files), "analisados" if a.dry_run else "convertidos"), tot)


if __name__ == "__main__":
    main()
