"""Versión Markdown de una página ya generada, para los agentes de IA que la piden (Accept: text/markdown)."""
import re
from html.parser import HTMLParser

VOID = {"img", "br", "input", "source", "meta", "link", "hr", "wbr"}
SKIP = {"svg", "script", "style", "video", "img", "form", "template", "iframe"}
SKIP_CLASS = {"hero3__cue", "eyebrow", "svc__label"}
BLOCK = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "div", "section", "article", "details", "summary"}


class Node:
    def __init__(self, tag, attrs=()):
        self.tag, self.attrs, self.kids = tag, dict(attrs), []


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].kids.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].kids.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].kids.append(data)


def hidden(n):
    return (n.tag in SKIP or n.attrs.get("aria-hidden") == "true"
            or bool(SKIP_CLASS & set((n.attrs.get("class") or "").split())))


def find(n, tags):
    for k in n.kids:
        if isinstance(k, Node) and not hidden(k):
            if k.tag in tags:
                return k
            r = find(k, tags)
            if r:
                return r
    return None


def page_to_md(html, base, lang_path="/"):
    def url(h):
        return base + lang_path + h if h.startswith("#") else base + h if h.startswith("/") else h

    def inline(n, links=True):
        out = ""
        for k in n.kids:
            if isinstance(k, str):
                out += k
            elif k.tag == "br":
                out += " "
            elif not hidden(k):
                t = inline(k, links)
                if re.fullmatch(r"\s*\(?\d\d\)?\s*", t):  # numeración decorativa
                    continue
                if k.tag == "a" and links and k.attrs.get("href") and t:
                    t = f"[{t}]({url(k.attrs['href'])}) "
                elif k.tag in ("strong", "b") and t:
                    t = f"**{t}** "
                elif k.tag == "button" and t:
                    t = f"**{t}:** "
                elif k.tag in ("span", "div", "p"):
                    t = f" {t} "
                out += t
        return re.sub(r"\s+([.,;:)])", r"\1", re.sub(r"\s+", " ", out)).strip()

    def walk(n, out):
        buf = Node("p")

        def flush():
            t = inline(buf)
            if t:
                out.append(t)
            buf.kids = []
        for k in n.kids:
            if isinstance(k, str):
                buf.kids.append(k)
                continue
            if hidden(k):
                continue
            title = find(k, {"h3"}) if k.tag == "a" else None
            if title:
                flush()
                tag = find(k, {"p"})
                out.append(f"- [{inline(title, False)}]({url(k.attrs.get('href', '/'))})" + (f": {inline(tag, False)}" if tag else ""))
            elif k.tag in ("h1", "h2", "h3", "h4"):
                flush()
                out.append("#" * int(k.tag[1]) + " " + inline(k))
            elif k.tag == "summary":
                flush()
                out.append("### " + inline(k))
            elif k.tag == "li":
                flush()
                out.append("- " + inline(k))
            elif k.tag in BLOCK or find(k, BLOCK):
                flush()
                if k.tag == "p":
                    out.append(inline(k))
                else:
                    walk(k, out)
            else:
                buf.kids.append(k)
        flush()

    t = Tree()
    t.feed(re.search(r"<main.*?</main>", html, re.S).group(0))
    out = []
    walk(t.root, out)
    md = ""
    for i, b in enumerate(x for x in out if x):
        md += ("" if not i else "\n" if b.startswith("- ") and prev.startswith("- ") else "\n\n") + b
        prev = b
    return md + "\n"
