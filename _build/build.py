#!/usr/bin/env python3
"""Genera las páginas HTML estáticas de maarstudiocreativo.com.

Uso (desde la raíz del repositorio):  python3 _build/build.py
Edita los textos en _build/contenido.py y vuelve a ejecutar el script.
"""
import json, os, re, sys, html
from datetime import date
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Vista previa: PREVIEW=/ruta python3 _build/build.py genera una copia navegable con rutas relativas
# y huecos marcados para las fotos y vídeos pendientes. No toca los archivos del repositorio.
PREVIEW = os.environ.get("PREVIEW", "")
OUT = PREVIEW or ROOT
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contenido as C  # noqa: E402

SITE = C.SITE
TODAY = date.today().isoformat()
_dims = {}


def dims(name, w):
    key = (name, w)
    if key not in _dims:
        with Image.open(os.path.join(ROOT, "assets/img", f"{name}-{w}.webp")) as im:
            _dims[key] = im.size
    return _dims[key]


def slot(label, detail, kind="foto", ratio="4/5"):
    """Hueco para material pendiente: solo se ve en la vista previa."""
    if not PREVIEW:
        return ""
    icon = "▶" if kind == "video" else "◻"
    return (f'<div class="slot" style="aspect-ratio:{ratio}"><span class="slot__icon">{icon}</span>'
            f'<strong>{e(label)}</strong><span>{e(detail)}</span></div>')


HUECOS = bool(PREVIEW) and os.environ.get("HUECOS", "1") == "1"


def img(name, alt, sizes="(min-width: 900px) 50vw, 100vw", eager=False, cls=""):
    w, h = dims(name, 800)
    if HUECOS:
        fmt = "vertical" if h > w * 1.05 else ("horizontal" if w > h * 1.05 else "cuadrada")
        return (f'<div class="slot slot--img" style="aspect-ratio:{w}/{h}"><span class="slot__icon">◻</span>'
                f'<strong>Foto {fmt}</strong><span>{e(alt)}</span></div>')
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/assets/img/{name}-800.webp" srcset="/assets/img/{name}-800.webp 800w, '
            f'/assets/img/{name}-1600.webp 1600w" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" {load} decoding="async">')


def e(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG_ID = SITE["url"] + "/#organizacion"
PERSON_ID = SITE["url"] + "/#mar-fabregas"


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": ORG_ID,
        "name": SITE["name"],
        "url": SITE["url"] + "/",
        "logo": SITE["url"] + "/assets/img/logo-maar-studio.png",
        "image": SITE["url"] + "/assets/img/mar-fabregas-maar-studio-1600.webp",
        "description": C.HOME["description"],
        "telephone": SITE["phone"],
        "email": SITE["email"],
        "address": {"@type": "PostalAddress", "addressRegion": "Illes Balears", "addressLocality": "Mallorca", "addressCountry": "ES"},
        "areaServed": {"@type": "Place", "name": "Mallorca"},
        "knowsLanguage": ["es", "ca", "en"],
        "priceRange": "€€",
        "founder": {"@id": PERSON_ID},
        "sameAs": SITE["same_as"],
        "knowsAbout": ["Marketing para restaurantes", "Marketing hotelero", "Gestión de redes sociales", "Creación de contenido",
                        "Meta Ads", "Google Ads", "SEO local", "Marketing de influencers", "Relaciones con la prensa"],
    }


def person_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Mar Fàbregas",
        "jobTitle": "Fundadora y directora de Maar Studio Creativo",
        "description": C.ABOUT["schema"],
        "worksFor": {"@id": ORG_ID},
        "homeLocation": {"@type": "Place", "name": "Mallorca"},
        "knowsLanguage": ["es", "ca", "en"],
        "image": SITE["url"] + "/assets/img/mar-fabregas-maar-studio-1600.webp",
        "sameAs": [SITE["linkedin"]],
    }


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE["url"] + u} for i, (n, u) in enumerate(items)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def service_schema(p):
    s = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p["service_type"],
         "description": p["description"], "url": SITE["url"] + p["path"], "provider": {"@id": ORG_ID},
         "areaServed": {"@type": "Place", "name": "Mallorca"},
         "audience": {"@type": "BusinessAudience", "audienceType": p.get("audience", "Restaurantes, hoteles y agroturismos")}}
    if p.get("prices"):
        s["offers"] = [{"@type": "Offer", "name": n, "priceCurrency": "EUR",
                        "priceSpecification": {"@type": "PriceSpecification", "minPrice": v, "priceCurrency": "EUR"}}
                       for n, v, _ in p["prices"]]
    return s


# ---------- piezas de HTML ----------

def header(path):
    over = path == "/"
    def a(href, label):
        cur = ' aria-current="page"' if href == path else ""
        return f'<a class="roll" href="{href}"{cur}><span data-t="{e(label)}">{e(label)}</span></a>'
    serv = "".join(f"<li>{a(u, l)}</li>" for u, l in C.NAV_SERVICES)
    logo = "logo-maar.webp" if over else "logo-maar-burdeos.webp"
    year = SITE.get("founded", "")
    since = f"<span>Desde {e(year)}</span>" if year else ("<span>Desde [año]</span>" if PREVIEW else "")
    menu_links = [("/", "Inicio"), ("/restaurantes/", "Restaurantes"), ("/hoteles-y-agroturismos/", "Hoteles y agroturismos"),
                  ("/#servicios", "Servicios"), ("/proyectos/", "Proyectos"), ("/contacto/", "Contacto")]
    big = "".join(f'<li><a href="{u}"><span class="menu__n">{i:02d}</span>{e(l)}</a></li>' for i, (u, l) in enumerate(menu_links, 1))
    msub = "".join(f'<li><a href="{u}">{e(l)}</a></li>' for u, l in C.NAV_SERVICES)
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top{" top--over" if over else ""}"><div class="wrap top__in">
{"" if over else f'<a class="top__logo" href="/" aria-label="Maar Studio Creativo, inicio"><img src="/assets/img/{logo}" width="480" height="199" alt="Maar Studio Creativo"></a>'}
<div class="top__info">{since}<span>En Mallorca</span><time data-clock>--:--:--</time></div>
<nav class="top__nav" aria-label="Principal"><ul>
<li>{a("/", "Inicio")}</li>
<li>{a("/restaurantes/", "Restaurantes")}</li>
<li>{a("/hoteles-y-agroturismos/", "Hoteles")}</li>
<li class="has-sub">{a("/#servicios", "Servicios")}<ul class="sub">{serv}</ul></li>
<li>{a("/proyectos/", "Proyectos")}</li>
<li>{a("/contacto/", "Contacto")}</li>
</ul></nav>
<button class="top__menu" type="button" data-menu-open aria-controls="menu" aria-expanded="false">Menú</button>
</div></header>
<button class="fab" type="button" data-menu-open aria-controls="menu" aria-expanded="false"><span>Menú</span><i aria-hidden="true"></i></button>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menú" hidden>
<div class="wrap menu__in">
<div class="menu__top"><span>Maar Studio Creativo</span><button type="button" class="menu__close" data-menu-close>Cerrar</button></div>
<ul class="menu__big">{big}</ul>
<div class="menu__foot"><div><span class="menu__label">(servicios)</span><ul>{msub}</ul></div>
<div><span class="menu__label">(contacto)</span><ul><li><a href="{SITE["whatsapp"]}">WhatsApp</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li><a href="{SITE["instagram"]}" rel="noopener">Instagram</a></li></ul></div></div>
</div></div>'''


WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35zM12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88zm8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z"/></svg>'


def footer():
    serv = "".join(f'<li><a href="{u}">{e(l)}</a></li>' for u, l in C.NAV_SERVICES)
    return f'''<footer class="foot"><div class="wrap">
<p class="foot__mark" aria-hidden="true">Maar Studio Creativo</p>
<div class="foot__grid">
<div><span class="foot__label">(páginas)</span><ul><li><a href="/">Inicio</a></li><li><a href="/restaurantes/">Restaurantes</a></li><li><a href="/hoteles-y-agroturismos/">Hoteles y agroturismos</a></li><li><a href="/proyectos/">Proyectos</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contacto/">Contacto</a></li></ul></div>
<div><span class="foot__label">(servicios)</span><ul>{serv}</ul></div>
<div><span class="foot__label">(redes)</span><ul><li><a href="{SITE["instagram"]}" rel="noopener">Instagram</a></li><li><a href="{SITE["linkedin"]}" rel="noopener">LinkedIn</a></li></ul></div>
<div><span class="foot__label">(contacto)</span><ul><li><a href="{SITE["whatsapp"]}">WhatsApp</a></li><li><a href="tel:{SITE["phone"].replace(" ", "")}">{SITE["phone"]}</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li>Mallorca, Illes Balears</li></ul></div>
<div><span class="foot__label">(legal)</span><ul><li><a href="/aviso-legal.html">Aviso legal</a></li><li><a href="/politica-privacidad.html">Privacidad</a></li><li><a href="/politica-cookies.html">Cookies</a></li></ul></div>
</div>
<div class="foot__bottom"><span>© {date.today().year} Maar Studio Creativo · Todos los derechos reservados</span><a href="#top">↑ Volver arriba</a></div>
</div></footer>
<a class="wa-float" href="{SITE["whatsapp"]}" aria-label="Escríbenos por WhatsApp">{WA_ICON}</a>'''


def layout(path, title, description, body, schemas, noindex=False, og_image="mar-fabregas-maar-studio", body_class=""):
    url = SITE["url"] + path
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    # hreflang: de momento solo castellano. Cuando existan /en/ y /ca/ se añaden aquí.
    alt = f'<link rel="alternate" hreflang="es" href="{url}">\n<link rel="alternate" hreflang="x-default" href="{url}">'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{robots}
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Maar Studio Creativo">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE["url"]}/assets/img/{og_image}-1600.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/assets/img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/favicon-180.png">
<meta name="theme-color" content="#13273D">
<link rel="preload" href="/assets/fonts/noto-serif-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/be-vietnam-pro-300.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{"".join(ld(s) for s in schemas)}
</head>
<body id="top"{f' class="{body_class}"' if body_class else ""}>
{header(path)}
<main id="contenido">
{body}
</main>
{footer()}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


def faq_html(faqs, title="Preguntas frecuentes"):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    return f'<section class="section" id="preguntas"><div class="wrap"><h2>{e(title)}</h2><div class="faq">{items}</div></div></section>'


def cta_html(title=None, text=None):
    title = title or C.CTA["title"]
    text = text or C.CTA["text"]
    return f'''<section class="section section--red cta"><div class="wrap">
<h2>{e(title)}</h2><p class="lead">{e(text)}</p>
<div class="btns"><a class="btn btn--light" href="/contacto/">Agenda una llamada</a><a class="btn btn--ghost" href="{SITE["whatsapp"]}">Escríbenos por WhatsApp</a></div>
</div></section>'''


def case_links(c):
    """Páginas de sector y servicio relacionadas con un proyecto, según su etiqueta y servicios."""
    out = []
    if c["tag"].startswith("Restauración"):
        out.append({"title": "Marketing para restaurantes", "href": "/restaurantes/", "text": "Cómo ayudamos a restaurantes de Mallorca a llenar mesas todo el año."})
    sv = c["services"].lower()
    if "redes" in sv or "contenido" in sv:
        out.append({"title": "Redes sociales y contenido", "href": "/redes-sociales-contenido-influencers/", "text": "Fotos, vídeos y gestión de redes con fotógrafos y videógrafos para cada proyecto."})
    if "meta ads" in sv:
        out.append({"title": "Publicidad online", "href": "/publicidad-online/", "text": "Campañas en Meta Ads y Google Ads orientadas a reservas y visitas."})
    if len(out) < 3:
        out.append({"title": "SEO local", "href": "/seo-local/", "text": "Para que te encuentren en Google Maps y en las respuestas de la IA."})
    return out[:3]


def project_cards(keys):
    out = []
    for k in keys:
        c = C.CASES[k]
        if c["photos"]:
            n, a = c["photos"][0]
            media = img(n, a, sizes="(min-width: 1024px) 33vw, (min-width: 700px) 50vw, 100vw")
        elif PREVIEW:
            media = slot(f"Portada de {c['name']}", "Pendiente de recibir", ratio="4/5")
        else:
            media = f'<div class="project__ph"><span>{e(c["name"])}</span></div>'
        out.append(f'<a class="project" href="/proyectos/{k}/"><div class="project__media">{media}</div>'
                   f'<div class="project__meta"><h3>{e(c["name"])}</h3><span class="project__n">({len(out)+1:02d})</span></div>'
                   f'<span class="project__tag">{e(c["tag"])}</span></a>')
    return '<div class="projects">' + "".join(out) + "</div>"


def label(text):
    return f'<span class="eyebrow">{e(text)}</span>'


def service_rows(items):
    rows = []
    for i, it in enumerate(items, 1):
        price = f'<span class="srow__price">{e(it["price"])}</span>' if it.get("price") else ""
        rows.append(f'<a class="srow" href="{it["href"]}"><span class="srow__n">{i:02d}</span><h3>{e(it["title"])}</h3>'
                    f'<p>{e(it["text"])}</p>{price}<span class="srow__go" aria-hidden="true">→</span></a>')
    return '<div class="srows">' + "".join(rows) + "</div>"


def service_blocks(items):
    """Servicios con imagen fija (sticky) que cambia al hacer scroll en escritorio; en móvil, cada servicio lleva su foto."""
    out, pics = [], []
    for i, it in enumerate(items, 1):
        lis = "".join(f"<li>{e(x)}</li>" for x in it.get("items", []))
        im = it.get("image")
        inline = f'<figure class="sblock__img">{img(im[0], im[1], sizes="100vw")}</figure>' if im else ""
        if im:
            pics.append(f'<figure class="sstage__pic{" is-on" if i == 1 else ""}" data-i="{i}">{img(im[0], im[1], sizes="40vw")}</figure>')
        out.append(f'<article class="sblock{" is-on" if i == 1 else ""}" data-i="{i}">{inline}<span class="sblock__n">{i:02d}</span><h3><a href="{it["href"]}">{e(it["title"])}</a></h3>'
                   f'<p>{e(it["text"])}</p>{f"<ul>{lis}</ul>" if lis else ""}'
                   f'<a class="more" href="{it["href"]}">Ver servicio</a></article>')
    if pics:
        return (f'<div class="sscroll"><div class="sstage" aria-hidden="true">{"".join(pics)}</div>'
                f'<div class="slist">{"".join(out)}</div></div>')
    return '<div class="sblocks">' + "".join(out) + "</div>"


def steps_html():
    H = C.HOME
    steps = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in H["steps"])
    return (f'<section class="section section--cream"><div class="wrap"><div class="head">{label("Cómo trabajamos")}<h2>{e(H["steps_title"])}</h2>'
            f'<p class="lead">{e(H["steps_lead"])}</p></div><ol class="steps">{steps}</ol></div></section>')


def sector_tiles(items):
    out = []
    for it in items:
        if PREVIEW and it.get("slot"):
            media = slot(it["slot"], "Pendiente de recibir", ratio="4/5")
        else:
            n, a = it["image"]
            media = img(n, a, sizes="(min-width: 900px) 50vw, 100vw")
        out.append(f'<a class="tile" href="{it["href"]}"><div class="tile__media">{media}</div>'
                   f'<h3>{e(it["title"])}</h3><p>{e(it["text"])}</p><span class="more">{e(it["more"])}</span></a>')
    return '<div class="tiles">' + "".join(out) + "</div>"


def marquee(words):
    run = "".join(f"<span>{e(w)}</span><span aria-hidden=\"true\">·</span>" for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee__track">{run}{run}{run}{run}</div></div>'


def prices_html(prices, note):
    rows = "".join(f"<tr><td>{e(n)}<br><span class=\"note\">{e(d)}</span></td><td>desde {v:,} €".replace(",", ".") + "</td></tr>" for n, v, d in prices)
    return f'<table class="prices"><tbody>{rows}</tbody></table><p class="note">{e(note)}</p>'


def crumbs_html(items):
    parts = []
    for i, (n, u) in enumerate(items):
        parts.append(f'<a href="{u}">{e(n)}</a>' if i < len(items) - 1 else f'<span aria-current="page">{e(n)}</span>')
    return '<nav class="crumbs" aria-label="Migas de pan">' + "<span>›</span>".join(parts) + "</nav>"


def cards(items, cls="grid--3"):
    out = []
    for it in items:
        price = f'<p class="price">{e(it["price"])}</p>' if it.get("price") else ""
        if it.get("href"):
            out.append(f'<a class="card card--link" href="{it["href"]}"><h3>{e(it["title"])}</h3><p>{e(it["text"])}</p>{price}<span class="more">{e(it.get("more", "Ver más"))}</span></a>')
        else:
            out.append(f'<div class="card"><h3>{e(it["title"])}</h3><p>{e(it["text"])}</p>{price}</div>')
    return f'<div class="grid {cls}">' + "".join(out) + "</div>"


def relativize(html_text, path):
    import re
    depth = 0 if path == "/" or path.endswith(".html") and path.count("/") == 1 else path.strip("/").count("/") + 1
    pre = "../" * depth

    def fix(u):
        if u.startswith("//"):
            return u
        frag = ""
        if "#" in u:
            u, frag = u.split("#", 1)
            frag = "#" + frag
        u = u.lstrip("/")
        if u == "" or u.endswith("/"):
            u += "index.html"
        return pre + u + frag
    html_text = re.sub(r'(href|src|poster|action)="(/[^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', html_text)
    html_text = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + re.sub(r'(?<![\w.])/(assets/\S+)', lambda n: pre + n.group(1), m.group(1)) + '"', html_text)
    banner = ('<div onclick="this.remove()" title="Tocar para ocultar" style="cursor:pointer;position:fixed;left:50%;transform:translateX(-50%);bottom:.75rem;z-index:3000;text-align:center;font-size:.68rem!important;background:#FAF8F5;color:#4B0100;border:1px solid #4B0100;font-size:.75rem;padding:.45rem .8rem;max-width:20rem;line-height:1.4">'
              'Vista previa · los recuadros rayados son huecos para fotos (toca para ocultar este aviso)</div>')
    html_text = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + banner, html_text, count=1)
    html_text = html_text.replace('<form class="form"', '<form class="form" onsubmit="event.preventDefault();this.querySelector(\'button\').textContent=\'En la vista previa el formulario no se envía\'"')
    return html_text


def write(path, content):
    if PREVIEW:
        content = relativize(content, path)
    rel = path.strip("/")
    out = os.path.join(OUT, rel, "index.html") if not rel.endswith(".html") else os.path.join(OUT, rel)
    if path == "/":
        out = os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    print("  ", os.path.relpath(out, ROOT))


# ---------- páginas ----------

def hero_media():
    if HUECOS:
        return slot("Foto de portada", "Vertical (4:5 o 2:3), mín. 1600 px de alto · una persona o un plato con fuerza", ratio="auto")
    return img(C.HOME["poster"], C.HOME["poster_alt"], sizes="100vw", eager=True)


def pic(pair, sizes="100vw", label=None, ratio="4/5"):
    """Foto de contenido.py o, si falta, hueco en la vista previa."""
    name, alt = pair
    if name and not HUECOS:
        return img(name, alt, sizes=sizes)
    if name and HUECOS:
        return img(name, alt, sizes=sizes)
    return slot(label or "Foto pendiente", alt, ratio=ratio)


def home_projects():
    H = C.HOME
    keys = H["cases"]
    cards = []
    for i, k in enumerate(keys):
        c = C.CASES[k]
        wide = False
        if c["photos"]:
            n, a = c["photos"][0]
            media = img(n, a, sizes="(min-width: 900px) 60vw, 100vw")
        else:
            media = slot(f"Portada de {c['name']}", "Pendiente de recibir", ratio="4/5")
        cards.append(f'<a class="pcard{" pcard--wide" if wide else ""}" href="/proyectos/{k}/"><div class="pcard__media" data-scalein>{media}</div>'
                     f'<div class="pcard__meta"><h3>{e(c["name"])}</h3><span>({i+1:02d})</span></div><p class="pcard__tag">{e(c["tag"])}</p></a>')
    return f'''<section class="works" id="proyectos"><div class="wrap works__in">
<div class="works__side"><div class="works__sticky"><h2 class="display">Proyectos</h2>
<a class="pill" href="/proyectos/">Ver todos</a>
<p>{e(H["cases_lead"])}</p></div></div>
<div class="works__cards">{"".join(cards)}</div></div>
<div class="wrap works__more"><a class="pill" href="/proyectos/">Ver todos los proyectos</a></div></section>'''


def home_why():
    H = C.HOME
    why = "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in H["why"])
    cnt = "".join(f'<li class="promise"><a href="{h}"><span class="promise__k">({e(k)})</span><span class="promise__t">{e(t)}</span><span class="promise__a" aria-hidden="true">→</span></a></li>' for k, t, h in H["promises"])
    return f'''<section class="why2 dark" id="por-que">
<div class="wrap why2__in"><h2 class="display display--xl">¿Por qué Maar Studio Creativo?</h2>
<p class="why2__text">{e(H["why_text"])}</p>
<ul class="promises">{cnt}</ul>
<ul class="why2__list">{why}</ul></div></section>'''


def home_social():
    H = C.HOME
    tabs, screens = [], []
    for i, (t, d, n, a) in enumerate(H["social_tabs"], 1):
        on = " is-on" if i == 1 else ""
        tabs.append(f'<li class="tab{on}" data-tab="{i}"><button type="button" aria-expanded="{"true" if i == 1 else "false"}"><span>{e(t)}</span><span class="tab__n">{i:02d}</span></button>'
                    f'<div class="tab__body"><p>{e(d)}</p></div></li>')
        media = img(n, a, sizes="320px") if not HUECOS else slot(f"Pantalla {i}", "Captura de tu Instagram · vertical 9:19", ratio="auto")
        screens.append(f'<div class="phone__screen{on}" data-screen="{i}">{media}</div>')
    return f'''<section class="section social" id="redes"><div class="wrap social__in">
<div>{label("Redes")}<h2 class="display">Descubre nuestras redes</h2><p class="lead">{e(H["social_lead"])}</p>
<a class="arrow" href="{SITE["instagram"]}" rel="noopener">Ver Instagram</a>
<ul class="tabs" data-tabs>{"".join(tabs)}</ul></div>
<div class="phone" aria-hidden="true"><div class="phone__frame"><div class="phone__notch"></div>{"".join(screens)}</div></div>
</div></section>'''


def home_services():
    H = C.HOME
    cards = []
    for i, it in enumerate(H["services"], 1):
        lis = "".join(f"<li>{e(x)}</li>" for x in it.get("items", []))
        cards.append(f'<article class="scard" style="--i:{i}"><div class="scard__head"><span>{i:02d}</span><h3><a href="{it["href"]}">{e(it["title"])}</a></h3></div>'
                     f'<p>{e(it["text"])}</p><ul>{lis}</ul><a class="arrow arrow--light" href="{it["href"]}">Ver servicio</a></article>')
    a, b = H["services_heading"]
    return f'''<section class="svc dark" id="servicios">
<div class="svc__stage"><div class="svc__bg">{pic(H["hero_bg_services"], label="Foto vertical", ratio="auto")}</div>
<div class="svc__title"><span class="svc__label">Servicios</span><h2 class="display display--xl">{e(a)}<br>{e(b)}</h2></div></div>
<div class="svc__cards">{"".join(cards)}</div></section>'''


def home_steps():
    H = C.HOME
    items = "".join(f'<details class="acc"><summary><span class="acc__n">{i:02d}</span><span class="acc__t">{e(t)}</span><i aria-hidden="true"></i></summary><p>{e(d)}</p></details>'
                    for i, (t, d) in enumerate(H["steps"], 1))
    return f'''<section class="section steps2" id="como-trabajamos"><div class="wrap">
<div class="steps2__imgs">{"".join(f'<div class="steps2__img" data-scalein>{pic(x, sizes="(min-width: 900px) 33vw, 50vw", label="Foto vertical", ratio="auto")}</div>' for x in H["steps_images"])}</div>
<div class="steps2__in"><div>{label("Cómo trabajamos")}<h2 class="display">Cómo trabajamos</h2><p class="lead">{e(H["steps_lead"])}</p></div>
<div class="accs">{items}</div></div></div></section>'''


def home_panels():
    H = C.HOME
    panels = []
    for i, (t, kicker, d, href, n, a) in enumerate(H["panels"]):
        if n:
            media = f'<div class="panel__media">{pic((n, a), sizes="(min-width: 900px) 34vw, 80vw", label=f"Foto de {t.lower()}", ratio="auto")}</div>'
            cls = "panel"
        else:
            media = ""
            ntype = sum(1 for x in H["panels"][:i] if not x[4])
            cls = "panel panel--type" + (" panel--alt" if ntype % 2 else "")
        panels.append(f'<a class="{cls}" href="{href}">{media}'
                      f'<div class="panel__txt"><h3>{e(t)}</h3><span>{e(kicker)}</span><p>{e(d)}</p></div></a>')
    return f'''<section class="hs dark" id="sectores" aria-label="Para quién trabajamos"><div class="hs__sticky">
<div class="hs__head"><span class="svc__label">Para quién trabajamos</span><h2 class="display">Especialistas en hostelería</h2></div>
<div class="hs__track">{"".join(panels)}</div></div></section>'''


def home_clients():
    H = C.HOME
    names = "".join(f'<span>{e(n)}</span>' for n in H["clients"])
    dup = "".join(f'<span aria-hidden="true">{e(n)}</span>' for n in H["clients"])
    return f'''<section class="clients" aria-label="Clientes de Maar Studio Creativo"><div class="wrap clients__head"><span class="svc__label">Han confiado en nosotros</span></div>
<div class="ticker"><div class="ticker__in">{names}{dup}</div></div></section>'''


def home_team():
    H, A = C.HOME, C.ABOUT
    return f'''<section class="section team" id="sobre-maar"><div class="wrap">
<div class="team__head">{label(H["about_label"])}<h2 class="display">{e(H["about_line"])}</h2></div>
<div class="team__grid"><div class="team__photo" data-scalein>{pic(("mar-fabregas-maar-studio", "Mar Fàbregas, periodista y fundadora de Maar Studio Creativo"), sizes="(min-width: 900px) 55vw, 100vw")}</div>
<div class="team__card"><div class="team__name"><strong>Mar Fàbregas</strong><span>Periodista y fundadora</span></div>
<h3 class="sub">{e(A["title"])}</h3>{A["html"]}<a class="arrow" href="{SITE["linkedin"]}" rel="noopener">Mar Fàbregas en LinkedIn</a></div></div></div></section>'''


def home_faq():
    H = C.HOME
    items = "".join(f'<details class="acc"><summary><span class="acc__n">{i:02d}</span><span class="acc__t">{e(q)}</span><i aria-hidden="true"></i></summary><p>{e(a)}</p></details>'
                    for i, (q, a) in enumerate(H["faqs"], 1))
    return f'''<section class="section" id="preguntas"><div class="wrap steps2__in"><div>{label("Preguntas frecuentes")}<h2 class="display">Preguntas frecuentes</h2></div>
<div class="accs">{items}</div></div></section>'''


def build_home():
    H = C.HOME
    body = f'''
<div class="curtain">
<section class="hero3 dark"><div class="hero3__frame"><div class="hero3__media">{hero_media()}</div></div>
<div class="hero3__mark" aria-hidden="true"><span class="hero3__l">Maar</span><span class="hero3__r">Studio</span><span class="hero3__c">Creativo</span></div>
<div class="wrap hero3__bottom"><h1>{H["h1_html"]}</h1><div class="hero3__cta"><a class="pill pill--light" href="/contacto/">Hablemos</a><span class="hero3__cue">Desliza</span></div></div></section>
<section class="welcome"><div class="wrap welcome__in">
<div class="welcome__title"><span>Bienvenida a</span><strong>Maar Studio Creativo</strong></div>
<p class="welcome__text" data-words>{H["answer"]}</p></div></section>
</div>
{home_projects()}
{home_why()}
{home_social()}
{home_services()}
{home_steps()}
{home_panels()}
{home_clients()}
{home_team()}
{home_faq()}
{cta_html()}'''
    schemas = [org_schema(), person_schema(),
               {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE["url"] + "/#web", "name": SITE["name"],
                "url": SITE["url"] + "/", "inLanguage": "es", "publisher": {"@id": ORG_ID}},
               faq_schema(H["faqs"])]
    write("/", layout("/", H["title"], H["description"], body, schemas, body_class="home"))


def build_landing(p):
    crumbs = [("Inicio", "/")] + ([("Servicios", "/#servicios")] if p.get("is_service") else []) + [(p["crumb"], p["path"])]
    secs = []
    for i, s in enumerate(p["sections"]):
        cls = "section section--cream" if i % 2 == 0 else "section"
        inner = s.get("html", "")
        if s.get("list"):
            inner += '<ul class="list">' + "".join(f"<li>{x}</li>" for x in s["list"]) + "</ul>"
        if s.get("cards"):
            inner += service_blocks(s["cards"])
        if PREVIEW and s.get("slot") and not s.get("image"):
            secs.append(f'<section class="{cls}" id="{s.get("id", "")}"><div class="wrap split{" split--rev" if i % 2 else ""}"><div><h2>{e(s["title"])}</h2>{inner}</div><div>{slot(s["slot"], "Pendiente de recibir")}</div></div></section>')
            continue
        if s.get("image"):
            n, a = s["image"]
            secs.append(f'<section class="{cls}" id="{s.get("id", "")}"><div class="wrap split{" split--rev" if i % 2 else ""}"><div><h2>{e(s["title"])}</h2>{inner}</div><div>{img(n, a)}</div></div></section>')
        else:
            secs.append(f'<section class="{cls}" id="{s.get("id", "")}"><div class="wrap"><h2>{e(s["title"])}</h2>{inner}</div></section>')
    prices = ""
    if p.get("prices"):
        prices = f'<section class="section" id="precios"><div class="wrap"><h2>{e(p.get("prices_title", "Precios"))}</h2>{prices_html(p["prices"], p["prices_note"])}</div></section>'
    cases = ""
    if p.get("cases"):
        cases = (f'<section class="section" id="proyectos"><div class="wrap"><div class="head head--row"><div>{label("Proyectos")}<h2>{e(p["cases_title"])}</h2></div>'
                 '<a class="link" href="/proyectos/">Ver todos los proyectos</a></div>' + project_cards(p["cases"]) + '</div></section>')
    related = ""
    if p.get("related"):
        related = f'<section class="section"><div class="wrap"><h2>{e(p.get("related_title", "También te puede interesar"))}</h2>{cards(p["related"], "grid--3")}</div></section>'
    if PREVIEW and p.get("video_slot"):
        hero_m = slot(p["video_slot"], "Vídeo vertical 4:5 o 9:16, sin sonido, en bucle", "video", "4/5")
    else:
        hn = p.get("hero", p.get("og", "mar-fabregas-maar-studio"))
        hero_m = img(hn, p.get("hero_alt", p["h1"]), sizes="(min-width: 900px) 45vw, 100vw", eager=True)
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<div class="page-hero__grid"><div><span class="eyebrow">{e(p["eyebrow"])}</span><h1>{e(p["h1"])}</h1>
<p class="lead">{p["answer"]}</p>
<div class="btns"><a class="btn" href="/contacto/">Agenda una llamada</a>{f'<a class="btn btn--ghost" href="#precios">Ver precios</a>' if p.get("prices") else ''}</div></div>
<div class="page-hero__media">{hero_m}</div></div></div></section>
{"".join(secs)}
{prices}
{cases}
{steps_html() if not p.get("is_service") else ""}
{related}
{faq_html(p["faqs"])}
{cta_html(p.get("cta_title"), p.get("cta_text"))}'''
    schemas = [service_schema(p), crumbs_schema(crumbs), faq_schema(p["faqs"])]
    write(p["path"], layout(p["path"], p["title"], p["description"], body, schemas, og_image=p.get("og", "mar-fabregas-maar-studio")))


def build_projects():
    P = C.PROJECTS
    crumbs = [("Inicio", "/"), ("Proyectos", "/proyectos/")]
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<span class="eyebrow">Trabajo</span><h1>{e(P["h1"])}</h1><p class="lead">{e(P["lead"])}</p></div></section>
<section class="section"><div class="wrap">{project_cards(P["order"])}</div></section>
{cta_html()}'''
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE['url']}/proyectos/{k}/", "name": C.CASES[k]["name"]} for i, k in enumerate(P["order"])]
    schemas = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": P["h1"], "url": SITE["url"] + "/proyectos/",
                "description": P["description"], "publisher": {"@id": ORG_ID},
                "mainEntity": {"@type": "ItemList", "itemListElement": items}}, crumbs_schema(crumbs)]
    write("/proyectos/", layout("/proyectos/", P["title"], P["description"], body, schemas))
    order = P["order"]
    for i, k in enumerate(order):
        c = C.CASES[k]
        path = f"/proyectos/{k}/"
        cr = crumbs + [(c["name"], path)]
        gal = "".join(f"<figure>{img(n, a, sizes='(min-width: 900px) 50vw, 100vw')}</figure>" for n, a in c["photos"])
        if PREVIEW and not c["photos"]:
            gal = "".join(slot(f"Foto {j} de {c['name']}", "Pendiente de recibir", ratio="4/5") for j in range(1, 5))
        if PREVIEW:
            gal += slot(f"Reel de {c['name']}", "Vídeo vertical 9:16, se reproduce al pulsar", "video", "9/16")
        others = [order[(i + j) % len(order)] for j in (1, 2, 3)]
        services = f'<p class="project-meta"><span>Qué hicimos</span>{e(c["services"][:1].upper() + c["services"][1:])}.</p>' if c["services"] else ""
        body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(cr)}<span class="eyebrow">{e(c["tag"])}</span><h1>{e(c["name"])}</h1><p class="lead">{e(c["tagline"])}</p></div></section>
<section class="section"><div class="wrap project-body"><div class="prose"><p>{c["text"]}</p></div>{services}</div>
{f'<div class="wrap"><div class="project-gallery">{gal}</div></div>' if gal else ""}</section>
<section class="section section--cream"><div class="wrap"><h2>Servicios de este proyecto</h2>{cards(case_links(c), "grid--3")}</div></section>
<section class="section"><div class="wrap"><h2>Otros proyectos</h2>{project_cards(others)}</div></section>
{cta_html()}'''
        desc = f"{c['name']}: {c['tagline']} Proyecto de Maar Studio Creativo en Mallorca."
        work = {"@context": "https://schema.org", "@type": "CreativeWork", "name": f"{c['name']} · Maar Studio Creativo",
                "url": SITE["url"] + path, "description": c["tagline"], "creator": {"@id": ORG_ID},
                "about": {"@type": "Organization", "name": c["name"]}, "locationCreated": {"@type": "Place", "name": "Mallorca"}}
        if c["photos"]:
            work["image"] = [f"{SITE['url']}/assets/img/{n}-1600.webp" for n, _ in c["photos"]]
        write(path, layout(path, f"{c['name']} · Proyecto de Maar Studio Creativo", desc, body, [work, crumbs_schema(cr)],
                           og_image=c["photos"][0][0] if c["photos"] else "mar-fabregas-maar-studio"))


def build_contact():
    P = C.CONTACT
    opts = "".join(f"<option>{e(o)}</option>" for o in P["types"])
    booking = (f'<a class="btn" href="{SITE["booking_url"]}" rel="noopener">Ver disponibilidad y reservar</a>' if SITE.get("booking_url")
               else f'<a class="btn" href="{SITE["whatsapp"]}">Pídenos una cita por WhatsApp</a>')
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html([("Inicio", "/"), ("Contacto", "/contacto/")])}<span class="eyebrow">Contacto</span><h1>{e(P["h1"])}</h1><p class="lead">{e(P["lead"])}</p></div></section>
<section class="section"><div class="wrap split" style="align-items:start">
<div><h2>Cuéntanos tu proyecto</h2>
<form class="form" action="/contacto/enviar.php" method="post">
<div><label for="f-nombre">Nombre</label><input id="f-nombre" name="nombre" required autocomplete="name"></div>
<div><label for="f-negocio">Negocio</label><input id="f-negocio" name="negocio" autocomplete="organization"></div>
<div><label for="f-tipo">Tipo de negocio</label><select id="f-tipo" name="tipo">{opts}</select></div>
<div><label for="f-email">Email</label><input id="f-email" type="email" name="email" required autocomplete="email"></div>
<div><label for="f-tel">Teléfono (opcional)</label><input id="f-tel" type="tel" name="telefono" autocomplete="tel"></div>
<div><label for="f-msg">¿En qué te podemos ayudar?</label><textarea id="f-msg" name="mensaje" required></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-web">No rellenar</label><input id="f-web" name="web" tabindex="-1" autocomplete="off"></div>
<label class="check"><input type="checkbox" name="privacidad" required> <span>He leído y acepto la <a href="/politica-privacidad.html">política de privacidad</a>.</span></label>
<div><button class="btn" type="submit">Enviar</button></div>
<p class="note form__rgpd"><strong>Información básica sobre protección de datos.</strong> Responsable: Maar Studio Creativo. Finalidad: responder a tu consulta y, si lo pides, enviarte un presupuesto. Legitimación: tu consentimiento. Destinatarios: no se ceden datos a terceros salvo obligación legal. Derechos: acceso, rectificación, supresión y otros, escribiendo a {SITE["email"]}. Más información en la <a href="/politica-privacidad.html">política de privacidad</a>.</p>
</form></div>
<div><h2>Agenda una llamada</h2><p>{e(P["booking_text"])}</p><div class="btns">{booking}</div>
<h2 style="margin-top:3rem">Otras formas de contacto</h2><ul class="list">
<li>WhatsApp: <a href="{SITE["whatsapp"]}">{SITE["phone"]}</a></li>
<li>Teléfono: <a href="tel:{SITE["phone"].replace(" ", "")}">{SITE["phone"]}</a></li>
<li>Email: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>
<li>Instagram: <a href="{SITE["instagram"]}" rel="noopener">@maarstudio__</a></li>
<li>Trabajamos en toda Mallorca, en castellano, catalán e inglés, y con traductores para otros idiomas.</li></ul></div>
</div></section>'''
    write("/contacto/", layout("/contacto/", P["title"], P["description"], body,
                               [org_schema(), crumbs_schema([("Inicio", "/"), ("Contacto", "/contacto/")])]))
    ok = f'''<section class="page-hero"><div class="wrap"><h1>Gracias, hemos recibido tu mensaje</h1><p class="lead">Te respondemos en uno o dos días laborables. Si es urgente, escríbenos por <a href="{SITE["whatsapp"]}">WhatsApp</a>.</p><div class="btns"><a class="btn" href="/">Volver al inicio</a></div></div></section>'''
    write("/contacto/gracias/", layout("/contacto/gracias/", "Gracias · Maar Studio Creativo", "Mensaje recibido.", ok, [], noindex=True))
    ko = f'''<section class="page-hero"><div class="wrap"><h1>No hemos podido enviar tu mensaje</h1><p class="lead">Revisa que hayas rellenado los campos obligatorios o escríbenos directamente por <a href="{SITE["whatsapp"]}">WhatsApp</a> o a <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p><div class="btns"><a class="btn" href="/contacto/">Volver al formulario</a></div></div></section>'''
    write("/contacto/error/", layout("/contacto/error/", "Error · Maar Studio Creativo", "No se pudo enviar el mensaje.", ko, [], noindex=True))


def build_blog():
    B = C.BLOG
    cats = "".join(f"<li><strong>{e(n)}</strong> · {e(d)}</li>" for n, d in B["categories"])
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html([("Inicio", "/"), ("Blog", "/blog/")])}<span class="eyebrow">Blog</span><h1>{e(B["h1"])}</h1><p class="lead">{e(B["lead"])}</p></div></section>
<section class="section"><div class="wrap"><h2>Lo que vas a encontrar aquí</h2><ul class="list">{cats}</ul>
<p class="note">Estamos preparando los primeros artículos.</p></div></section>{cta_html()}'''
    # noindex mientras no haya artículos: una página vacía no aporta y puede restar.
    write("/blog/", layout("/blog/", B["title"], B["description"], body, [crumbs_schema([("Inicio", "/"), ("Blog", "/blog/")])], noindex=not B["posts"]))


def build_legal():
    import re
    def fill(v, label):
        return e(v) if v else f'<mark class="pending">{label} pendiente</mark>'
    for fname in ("aviso-legal.html", "politica-privacidad.html", "politica-cookies.html"):
        src = open(os.path.join(ROOT, "_build/legal", fname), encoding="utf-8").read()
        src = (src.replace("{TITULAR}", fill(C.LEGAL["titular"], "Nombre completo del titular"))
                  .replace("{NIF}", fill(C.LEGAL["nif"], "NIF")).replace("{DOMICILIO}", fill(C.LEGAL["domicilio"], "Domicilio")))
        title, updated = re.match(r"<!-- (.*?) \| (.*?) -->", src).groups()
        inner = src.split("-->", 1)[1]
        body = (f'<section class="page-hero"><div class="wrap">{crumbs_html([("Inicio", "/"), (title, "/" + fname)])}'
                f'<h1>{e(title)}</h1><p class="note">{e(updated)}</p></div></section>'
                f'<section class="section"><div class="wrap prose legal">{inner}</div></section>')
        write("/" + fname, layout("/" + fname, f"{title} · Maar Studio Creativo", f"{title} de maarstudiocreativo.com.", body, [], noindex=True))


def build_404():
    body = '''<section class="page-hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Puede que la dirección haya cambiado. Estas son las páginas principales:</p>
<ul class="list"><li><a href="/">Inicio</a></li><li><a href="/restaurantes/">Marketing para restaurantes</a></li><li><a href="/hoteles-y-agroturismos/">Marketing para hoteles y agroturismos</a></li><li><a href="/contacto/">Contacto</a></li></ul></div></section>'''
    write("/404.html", layout("/404.html", "Página no encontrada · Maar Studio Creativo", "Página no encontrada.", body, [], noindex=True))


def build_sitemap(pages):
    urls = "".join(f"<url><loc>{SITE['url']}{p}</loc><lastmod>{TODAY}</lastmod>"
                   f'<xhtml:link rel="alternate" hreflang="es" href="{SITE["url"]}{p}"/></url>' for p in pages)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("   sitemap.xml")


def build_llms():
    lines = [f"# {SITE['name']}", "", f"> {C.HOME['description']}", "", C.LLMS_INTRO, "", "## Páginas principales", ""]
    lines.append(f"- [Inicio y presentación]({SITE['url']}/): quién es Maar Studio Creativo, servicios y forma de trabajar")
    for p in C.LANDINGS:
        lines.append(f"- [{p['h1']}]({SITE['url']}{p['path']}): {p['description']}")
    lines.append(f"- [Proyectos]({SITE['url']}/proyectos/): {C.PROJECTS['description']}")
    for k in C.PROJECTS["order"]:
        c = C.CASES[k]
        lines.append(f"- [{c['name']}]({SITE['url']}/proyectos/{k}/): {c['tagline']}")
    lines += [f"- [Contacto]({SITE['url']}/contacto/): formulario, cita y WhatsApp", "", "## Datos clave", ""]
    lines += [f"- {x}" for x in C.LLMS_FACTS]
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("   llms.txt")


if __name__ == "__main__":
    print("Generando páginas:")
    build_home()
    for p in C.LANDINGS:
        build_landing(p)
    build_projects()
    build_contact()
    build_blog()
    build_legal()
    build_404()
    indexable = ["/"] + [p["path"] for p in C.LANDINGS] + ["/proyectos/"] + [f"/proyectos/{k}/" for k in C.PROJECTS["order"]] + ["/contacto/"] + (["/blog/"] if C.BLOG["posts"] else [])
    if not PREVIEW:
        build_sitemap(indexable)
        build_llms()
