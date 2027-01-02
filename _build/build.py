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
import contenido as C_ES  # noqa: E402
import contenido_ca, contenido_en  # noqa: E402
import i18n  # noqa: E402
import resenas as RS  # noqa: E402
from markdown import page_to_md  # noqa: E402
MODS = {"es": C_ES, "ca": contenido_ca, "en": contenido_en}
LANG = "es"
T = i18n.T["es"]

SITE = C.SITE
TODAY = date.today().isoformat()
_dims = {}
CHANGED = set()  # rutas cuyo HTML ha cambiado en esta generación (para el lastmod del sitemap)


import hashlib as _hl
ASSET_V = {k: _hl.md5(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:8] for k, p in (("css", "assets/css/site.css"), ("js", "assets/js/site.js"))}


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
# Zona de trabajo: toda Mallorca, con Palma como ciudad principal
AREA_SERVED = [{"@type": "AdministrativeArea", "name": "Mallorca", "sameAs": "https://en.wikipedia.org/wiki/Mallorca"},
               {"@type": "City", "name": "Palma", "sameAs": "https://en.wikipedia.org/wiki/Palma_de_Mallorca"},
               {"@type": "AdministrativeArea", "name": "Illes Balears"}]
PERSON_ID = SITE["url"] + "/#mar-fabregas"


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": ORG_ID,
        "name": SITE["name"],
        "url": SITE["url"] + "/",
        "logo": SITE["url"] + "/assets/img/logo-maar-studio.png",
        "image": SITE["url"] + "/assets/img/mar-fabregas-maar-studio-1600.webp",
        "description": C.HOME["description"],
        "slogan": C.HOME.get("slogan", C.HOME["h1_html"]),
        "telephone": SITE["phone"],
        "email": SITE["email"],
        "address": {"@type": "PostalAddress", **({"addressLocality": SITE["locality"], "postalCode": SITE["postal_code"]} if SITE.get("locality") else {"addressLocality": "Mallorca"}),
                    "addressRegion": "Illes Balears", "addressCountry": "ES"},
        **({"geo": {"@type": "GeoCoordinates", "latitude": SITE["geo"][0], "longitude": SITE["geo"][1]}} if SITE.get("geo") else {}),
        "areaServed": AREA_SERVED,
        "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": SITE["phone"], "email": SITE["email"],
                         "areaServed": "ES", "availableLanguage": ["Spanish", "Catalan", "English"]},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": T["catalog"], "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["h1"], "url": SITE["url"] + p["path"]}} for p in C.LANDINGS]},
        "knowsLanguage": ["es", "ca", "en"],
        "priceRange": "€€",
        "founder": {"@id": PERSON_ID},
        "sameAs": SITE["same_as"],
        "knowsAbout": T["knows"],
    }


def person_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Mar Fàbregas",
        "jobTitle": T["job"],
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
         "areaServed": AREA_SERVED,
         "audience": {"@type": "BusinessAudience", "audienceType": p.get("audience", T["audience"])}}
    if p.get("prices"):
        s["offers"] = [{"@type": "Offer", "name": n, "priceCurrency": "EUR",
                        "priceSpecification": {"@type": "PriceSpecification", "minPrice": v, "priceCurrency": "EUR"}}
                       for n, v, _ in p["prices"]]
    return s


# ---------- piezas de HTML ----------

def lang_links(path):
    out = []
    for l in i18n.LANGS:
        cur = ' aria-current="true"' if l == LANG else ""
        out.append(f'<a href="{i18n.PATH_TOKEN}{i18n.loc(path, l)}" hreflang="{i18n.HTML_LANG[l]}" lang="{i18n.HTML_LANG[l]}"{cur} title="{i18n.LANG_NAME[l]}">{i18n.LANG_SHORT[l]}</a>')
    return "".join(out)


def header(path):
    over = path == "/"
    def a(href, label):
        cur = ' aria-current="page"' if href == path else ""
        return f'<a class="roll" href="{href}"{cur}><span data-t="{e(label)}">{e(label)}</span></a>'
    serv = "".join(f"<li>{a(u, l)}</li>" for u, l in C.NAV_SERVICES)
    logo = "logo-maar.webp" if over else "logo-maar-burdeos.webp"
    year = SITE.get("founded", "")
    since = f"<span>{T['since']} {e(year)}</span>" if year else (f"<span>{T['since']} [año]</span>" if PREVIEW else "")
    menu_links = [("/", T["nav_home"]), ("/restaurantes/", T["nav_rest"]), ("/hoteles-y-agroturismos/", T["nav_hotels_long"]),
                  ("/#servicios", T["nav_services"]), ("/proyectos/", T["nav_projects"]), ("/sobre-mar/", T["nav_about"]), ("/contacto/", T["nav_contact"])]
    big = "".join(f'<li><a href="{u}"><span class="menu__n">{i:02d}</span>{e(l)}</a></li>' for i, (u, l) in enumerate(menu_links, 1))
    msub = "".join(f'<li><a href="{u}">{e(l)}</a></li>' for u, l in C.NAV_SERVICES)
    return f'''<a class="skip" href="#contenido">{T["skip"]}</a>
<header class="top{" top--over" if over else ""}"><div class="wrap top__in">
{"" if over else f'<a class="top__logo" href="/" aria-label="{T['home_aria']}"><img src="/assets/img/{logo}" width="480" height="199" alt="Maar Studio Creativo"></a>'}
<div class="top__info">{since}<span>{T["based"]}</span><time data-clock>--:--:--</time></div>
<nav class="top__nav" aria-label="{T["nav_aria"]}"><ul>
<li>{a("/", T["nav_home"])}</li>
<li>{a("/restaurantes/", T["nav_rest"])}</li>
<li>{a("/hoteles-y-agroturismos/", T["nav_hotels"])}</li>
<li class="has-sub">{a("/#servicios", T["nav_services"])}<ul class="sub">{serv}</ul></li>
<li>{a("/proyectos/", T["nav_projects"])}</li>
<li>{a("/sobre-mar/", T["nav_about"])}</li>
<li>{a("/contacto/", T["nav_contact"])}</li>
</ul></nav>
<nav class="top__lang" aria-label="{T["lang_aria"]}">{lang_links(path)}</nav>
<button class="top__menu" type="button" data-menu-open aria-controls="menu" aria-expanded="false">{T["menu"]}</button>
</div></header>
<button class="fab" type="button" data-menu-open aria-controls="menu" aria-expanded="false"><span>{T["menu"]}</span><i aria-hidden="true"></i></button>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="{T["menu"]}" hidden>
<div class="wrap menu__in">
<div class="menu__top"><span>Maar Studio Creativo</span><button type="button" class="menu__close" data-menu-close>{T["close"]}</button></div>
<ul class="menu__big">{big}</ul>
<div class="menu__foot"><div><span class="menu__label">{T["lbl_services"]}</span><ul>{msub}</ul></div>
<div><span class="menu__label">{T["lbl_lang"]}</span><div class="menu__lang">{lang_links(path)}</div></div>
<div><span class="menu__label">{T["lbl_contact"]}</span><ul><li><a href="{SITE["whatsapp"]}">WhatsApp</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li><a href="{SITE["instagram"]}" rel="noopener">Instagram</a></li></ul></div></div>
</div></div>'''


WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35zM12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88zm8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z"/></svg>'


def cookies_on():
    """El banner solo aparece si hay alguna herramienta configurada (y siempre en la vista previa)."""
    return bool(SITE.get("ga4_id") or SITE.get("meta_pixel_id") or PREVIEW)


def cookie_banner():
    if not cookies_on():
        return ""
    def opt(name, title, desc, fixed=False):
        attrs = ' checked disabled' if fixed else f' name="{name}"'
        return f'<label class="ck__opt"><input type="checkbox"{attrs}><span><strong>{T[title]}</strong> {T[desc]}</span></label>'
    return (f'<div class="ck" id="cookies" role="dialog" aria-modal="false" aria-label="{T["ck_aria"]}" hidden '
            f'data-ga="{e(SITE.get("ga4_id", ""))}" data-pixel="{e(SITE.get("meta_pixel_id", ""))}">'
            f'<p class="ck__t">{T["ck_title"]}</p><p class="ck__p">{T["ck_text"]} <a href="/politica-cookies.html">{T["ck_policy"]}</a></p>'
            f'<div class="ck__opts" hidden>{opt("", "ck_nec", "ck_nec_d", True)}{opt("analytics", "ck_an", "ck_an_d")}{opt("marketing", "ck_mk", "ck_mk_d")}</div>'
            f'<div class="ck__btns"><button type="button" data-ck="reject">{T["ck_reject"]}</button>'
            f'<button type="button" data-ck="config" data-save="{T["ck_save"]}">{T["ck_config"]}</button>'
            f'<button type="button" data-ck="accept">{T["ck_accept"]}</button></div></div>')


def footer(path="/"):
    serv = "".join(f'<li><a href="{u}">{e(l)}</a></li>' for u, l in C.NAV_SERVICES)
    return f'''<footer class="foot"><div class="wrap">
<p class="foot__mark" aria-hidden="true">Maar Studio Creativo</p>
<div class="foot__grid">
<div><span class="foot__label">{T["lbl_pages"]}</span><ul><li><a href="/">{T["nav_home"]}</a></li><li><a href="/restaurantes/">{T["nav_rest"]}</a></li><li><a href="/hoteles-y-agroturismos/">{T["nav_hotels_long"]}</a></li><li><a href="/proyectos/">{T["nav_projects"]}</a></li><li><a href="/sobre-mar/">{T["nav_about"]}</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contacto/">{T["nav_contact"]}</a></li></ul></div>
<div><span class="foot__label">{T["lbl_services"]}</span><ul>{serv}</ul></div>
<div><span class="foot__label">{T["lbl_social"]}</span><ul><li><a href="{SITE["instagram"]}" rel="noopener">Instagram</a></li><li><a href="{SITE["linkedin"]}" rel="noopener">LinkedIn</a></li></ul></div>
<div><span class="foot__label">{T["lbl_contact"]}</span><ul><li><a href="{SITE["whatsapp"]}">WhatsApp</a></li><li><a href="tel:{SITE["phone"].replace(" ", "")}">{SITE["phone"]}</a></li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li>{T["where"]}</li></ul></div>
<div><span class="foot__label">{T["lbl_legal"]}</span><ul><li><a href="/aviso-legal.html">{T["legal"]}</a></li><li><a href="/politica-privacidad.html">{T["privacy"]}</a></li><li><a href="/politica-cookies.html">{T["cookies"]}</a></li>{f'<li><button type="button" class="linkbtn" data-ck-open>{T["ck_open"]}</button></li>' if cookies_on() else ""}</ul></div>
<div><span class="foot__label">{T["lbl_lang"]}</span><div class="foot__lang">{lang_links(path)}</div></div>
</div>
<div class="foot__bottom"><span>© {date.today().year} Maar Studio Creativo · {T["rights"]}</span><a href="#top">{T["top"]}</a></div>
</div></footer>
<a class="wa-float" href="{SITE["whatsapp"]}" aria-label="{T["wa_write"]}">{WA_ICON}</a>
{cookie_banner()}'''


def layout(path, title, description, body, schemas, noindex=False, og_image="mar-fabregas-maar-studio", body_class=""):
    url = SITE["url"] + path
    tok = i18n.SITE_URL_TOKEN
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    alt = "\n".join(f'<link rel="alternate" hreflang="{i18n.HTML_LANG[l]}" href="{tok}{i18n.loc(path, l)}">' for l in i18n.LANGS)
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{tok}{path}">'
    return f'''<!DOCTYPE html>
<html lang="{i18n.HTML_LANG[LANG]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{robots}
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="{i18n.OG_LOCALE[LANG]}">
{"".join(f'<meta property="og:locale:alternate" content="{i18n.OG_LOCALE[l]}">' for l in i18n.LANGS if l != LANG)}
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
<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V["css"]}">
{"".join(ld(s) for s in schemas)}
</head>
<body id="top"{f' class="{body_class}"' if body_class else ""}>
{header(path)}
<main id="contenido">
{body}
</main>
{footer(path)}
<script src="/assets/js/site.js?v={ASSET_V["js"]}" defer></script>
</body>
</html>
'''


def faq_html(faqs, title=None):
    title = title or T["faq"]
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    return f'<section class="section" id="preguntas"><div class="wrap"><h2>{e(title)}</h2><div class="faq">{items}</div></div></section>'


def cta_html(title=None, text=None):
    title = title or C.CTA["title"]
    text = text or C.CTA["text"]
    return f'''<section class="section section--red cta"><div class="wrap">
<h2>{e(title)}</h2><p class="lead">{e(text)}</p>
<div class="btns"><a class="btn btn--light" href="/contacto/">{T["book"]}</a><a class="btn btn--ghost" href="{SITE["whatsapp"]}">{T["wa_write"]}</a></div>
</div></section>'''


def case_links(k):
    """Páginas de sector y servicio relacionadas con un proyecto, según su etiqueta y servicios (en castellano)."""
    c = C_ES.CASES[k]
    out = []
    if c["tag"].startswith("Restauración"):
        out.append({"title": T["cl_rest_t"], "href": "/restaurantes/", "text": T["cl_rest"]})
    sv = c["services"].lower()
    if "redes" in sv or "contenido" in sv:
        out.append({"title": T["cl_social_t"], "href": "/redes-sociales-contenido-influencers/", "text": T["cl_social"]})
    if "meta ads" in sv:
        out.append({"title": T["cl_ads_t"], "href": "/publicidad-online/", "text": T["cl_ads"]})
    if len(out) < 3:
        out.append({"title": T["cl_seo_t"], "href": "/seo-local/", "text": T["cl_seo"]})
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
                   f'<a class="more" href="{it["href"]}">{T["see_service"]}</a></article>')
    if pics:
        return (f'<div class="sscroll"><div class="sstage" aria-hidden="true">{"".join(pics)}</div>'
                f'<div class="slist">{"".join(out)}</div></div>')
    return '<div class="sblocks">' + "".join(out) + "</div>"


def steps_html():
    H = C.HOME
    steps = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in H["steps"])
    return (f'<section class="section section--cream"><div class="wrap"><div class="head">{label(T["how"])}<h2>{e(H["steps_title"])}</h2>'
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
    amount = (lambda v: f"€{v:,}") if LANG == "en" else (lambda v: f"{v:,} €".replace(",", "."))
    rows = "".join(f"<tr><td>{e(n)}<br><span class=\"note\">{e(d)}</span></td><td>{T['from']} {amount(v)}</td></tr>" for n, v, d in prices)
    return f'<table class="prices"><tbody>{rows}</tbody></table><p class="note">{e(note)}</p>'


def crumbs_html(items):
    parts = []
    for i, (n, u) in enumerate(items):
        parts.append(f'<a href="{u}">{e(n)}</a>' if i < len(items) - 1 else f'<span aria-current="page">{e(n)}</span>')
    return '<nav class="crumbs" aria-label="{T["crumbs"]}">' + "<span>›</span>".join(parts) + "</nav>"


def cards(items, cls="grid--3"):
    out = []
    for it in items:
        price = f'<p class="price">{e(it["price"])}</p>' if it.get("price") else ""
        if it.get("href"):
            out.append(f'<a class="card card--link" href="{it["href"]}"><h3>{e(it["title"])}</h3><p>{e(it["text"])}</p>{price}<span class="more">{e(it.get("more", T["see_more"]))}</span></a>')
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
              'Vista previa (toca para ocultar este aviso)</div>')
    html_text = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + banner, html_text, count=1)
    html_text = html_text.replace('<form class="form"', '<form class="form" onsubmit="event.preventDefault();this.querySelector(\'button\').textContent=\'En la vista previa el formulario no se envía\'"')
    return html_text


def write(path, content):
    content = i18n.localize_html(content, LANG).replace(i18n.SITE_URL_TOKEN, SITE["url"]).replace(i18n.PATH_TOKEN, "")
    path = i18n.loc(path, LANG)
    if PREVIEW:
        content = relativize(content, path)
    rel = path.strip("/")
    out = os.path.join(OUT, rel, "index.html") if not rel.endswith(".html") else os.path.join(OUT, rel)
    if path == "/":
        out = os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not PREVIEW:
        old = open(out, encoding="utf-8").read() if os.path.exists(out) else None
        if old != content:
            CHANGED.add(path)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    print("  ", os.path.relpath(out, ROOT))


# ---------- páginas ----------

def hero_media():
    if HUECOS:
        return slot("Foto de portada", "Vertical (4:5 o 2:3), mín. 1600 px de alto · una persona o un plato con fuerza", ratio="auto")
    return img(C.HOME["poster"], C.HOME["poster_alt"], sizes="(min-width: 900px) 40vw, 70vw", eager=True)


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
            media = img(n, a, sizes="(min-width: 900px) 30vw, 90vw")
        else:
            media = slot(f"Portada de {c['name']}", "Pendiente de recibir", ratio="4/5")
        cards.append(f'<a class="pcard{" pcard--wide" if wide else ""}" href="/proyectos/{k}/"><div class="pcard__media" data-scalein>{media}</div>'
                     f'<div class="pcard__meta"><h3>{e(c["name"])}</h3><span>({i+1:02d})</span></div><p class="pcard__tag">{e(c["tag"])}</p></a>')
    return f'''<section class="works" id="proyectos"><div class="wrap works__in">
<div class="works__side"><div class="works__sticky"><h2 class="display">{T["projects"]}</h2>
<a class="pill" href="/proyectos/">{T["see_all"]}</a>
<p>{e(H["cases_lead"])}</p></div></div>
<div class="works__cards">{"".join(cards)}</div></div>
<div class="wrap works__more"><a class="pill" href="/proyectos/">{T["see_all_projects"]}</a></div></section>'''


def home_why():
    H = C.HOME
    why = "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in H["why"])
    cnt = "".join(f'<li class="promise"><a href="{h}"><span class="promise__k">({e(k)})</span><span class="promise__t">{e(t)}</span><span class="promise__a" aria-hidden="true">→</span></a></li>' for k, t, h in H["promises"])
    return f'''<section class="why2 dark" id="por-que">
<div class="wrap why2__in"><h2 class="display display--xl">{T["why_title"]}</h2>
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
        if n.startswith("video:"):
            v = n[6:]
            media = (f'<video src="/assets/video/{v}.mp4" poster="/assets/img/{v}-poster.webp" muted loop playsinline preload="none" '
                     f'aria-label="{html.escape(a)}"></video>')
        else:
            media = img(n, a, sizes="320px")
        screens.append(f'<div class="phone__screen{on}" data-screen="{i}">{media}</div>')
    return f'''<section class="section social" id="redes"><div class="wrap social__in">
<div>{label(T["social_eyebrow"])}<h2 class="display">{e(H["social_title"])}</h2><p class="lead">{e(H["social_lead"])}</p>
<a class="arrow" href="{SITE["instagram"]}" rel="noopener">{T["see_ig"]}</a>
<ul class="tabs" data-tabs>{"".join(tabs)}</ul></div>
<div class="phone" aria-hidden="true"><div class="phone__frame"><div class="phone__notch"></div>{"".join(screens)}</div></div>
</div></section>'''


def home_services():
    H = C.HOME
    cards = []
    for i, it in enumerate(H["services"], 1):
        lis = "".join(f"<li>{e(x)}</li>" for x in it.get("items", []))
        cards.append(f'<article class="scard" style="--i:{i}"><div class="scard__head"><span>{i:02d}</span><h3><a href="{it["href"]}">{e(it["title"])}</a></h3></div>'
                     f'<p>{e(it["text"])}</p><ul>{lis}</ul><a class="arrow arrow--light" href="{it["href"]}">{T["see_service"]}</a></article>')
    a, b = H["services_heading"]
    return f'''<section class="svc dark" id="servicios">
<div class="svc__stage"><div class="svc__bg">{pic(H["hero_bg_services"], label="Foto vertical", ratio="auto")}</div>
<div class="svc__title"><span class="svc__label">{T["services"]}</span><h2 class="display display--xl">{e(a)}<br>{e(b)}</h2></div></div>
<div class="svc__cards">{"".join(cards)}</div></section>'''


def home_steps():
    H = C.HOME
    items = "".join(f'<details class="acc"><summary><span class="acc__n">{i:02d}</span><span class="acc__t">{e(t)}</span><i aria-hidden="true"></i></summary><p>{e(d)}</p></details>'
                    for i, (t, d) in enumerate(H["steps"], 1))
    return f'''<section class="section steps2" id="como-trabajamos"><div class="wrap">
<div class="steps2__imgs">{"".join(f'<div class="steps2__img" data-scalein>{pic(x, sizes="(min-width: 900px) 33vw, 50vw", label="Foto vertical", ratio="auto")}</div>' for x in H["steps_images"])}</div>
<div class="steps2__in"><div>{label(T["how"])}<h2 class="display">{T["how"]}</h2><p class="lead">{e(H["steps_lead"])}</p></div>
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
    return f'''<section class="hs dark" id="sectores" aria-label="{T["for_whom"]}"><div class="hs__sticky">
<div class="hs__head"><span class="svc__label">{T["for_whom"]}</span><h2 class="display">{T["specialists"]}</h2></div>
<div class="car"><div class="hs__track car__track" tabindex="0">{"".join(panels)}</div>
<button type="button" class="car__btn car__btn--prev" aria-label="{T["prev"]}"><svg viewBox="0 0 44 12" width="44" height="12" aria-hidden="true"><path d="M43 6H1M6 1 1 6l5 5" fill="none" stroke="currentColor" stroke-width="1"/></svg></button><button type="button" class="car__btn car__btn--next" aria-label="{T["next"]}"><svg viewBox="0 0 44 12" width="44" height="12" aria-hidden="true"><path d="M1 6h42M38 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1"/></svg></button>
<div class="car__count" aria-hidden="true"><span class="car__i">1</span> / {len(panels)}</div></div></div></section>'''


def home_clients():
    H = C.HOME
    names = "".join(f'<span>{e(n)}</span>' for n in H["clients"])
    dup = "".join(f'<span aria-hidden="true">{e(n)}</span>' for n in H["clients"])
    return f'''<section class="clients" aria-label="{T["clients_aria"]}"><div class="wrap clients__head"><span class="svc__label">{T["trusted"]}</span></div>
<div class="ticker"><div class="ticker__in">{names}{dup}</div></div></section>'''


def home_team():
    H, A = C.HOME, C.ABOUT
    return f'''<section class="section team" id="sobre-maar"><div class="wrap">
<div class="team__head">{label(H["about_label"])}<h2 class="display">{e(H["about_line"])}</h2></div>
<div class="team__grid"><div class="team__photo" data-scalein>{pic(("mar-fabregas-maar-studio", T["mar_alt"]), sizes="(min-width: 900px) 55vw, 100vw")}</div>
<div class="team__card"><div class="team__name"><strong>Mar Fàbregas</strong><span>{T["mar_role"]}</span></div>
<h3 class="sub">{e(A["title"])}</h3>{A["html"]}<a class="arrow" href="/sobre-mar/">{T["about_more"]}</a> <a class="arrow" href="{SITE["linkedin"]}" rel="noopener">{T["mar_li"]}</a></div></div></div></section>'''


def home_reviews():
    R = RS.T[LANG]
    star = '<svg viewBox="0 0 20 20"><path d="M10 1.5l2.6 5.6 6.1.7-4.5 4.2 1.2 6L10 15l-5.4 3 1.2-6L1.3 7.8l6.1-.7z"/></svg>'
    items = ""
    for r in RS.RESENAS:
        o = r["orig"]
        tr = "" if o == LANG else (f'<details class="rev__tr"><summary>{e(R["from"][o])} · <u>{e(R["see"])}</u></summary>'
                                   f'<p lang="{i18n.HTML_LANG[o]}">{e(r["text"][o])}</p></details>')
        items += (f'<figure class="rev__item"><blockquote><p>{R["quotes"][0]}{e(r["text"][LANG])}{R["quotes"][1]}</p></blockquote>{tr}'
                  f'<figcaption class="rev__who">{e(r["name"])}<span>{e(R["source"])}</span></figcaption></figure>')
    return f'''<section class="section rev" id="resenas"><div class="wrap">
<div class="rev__head"><div>{label(R["label"])}<h2 class="display">{e(R["title"])}</h2></div>
<a class="rev__score" href="{RS.FICHA}" rel="noopener"><span class="rev__n">{RS.NOTA[LANG]}</span><span><span class="rev__stars" aria-hidden="true">{star * 5}</span><small>{e(R["count"].format(n=RS.TOTAL))}</small></span></a></div>
<div class="rev__grid">{items}</div>
<a class="link rev__all" href="{RS.FICHA}" rel="noopener">{e(R["all"])}</a></div></section>'''


def home_faq():
    H = C.HOME
    items = "".join(f'<details class="acc"><summary><span class="acc__n">{i:02d}</span><span class="acc__t">{e(q)}</span><i aria-hidden="true"></i></summary><p>{e(a)}</p></details>'
                    for i, (q, a) in enumerate(H["faqs"], 1))
    return f'''<section class="section" id="preguntas"><div class="wrap steps2__in"><div>{label(T["faq"])}<h2 class="display">{T["faq"]}</h2></div>
<div class="accs">{items}</div></div></section>'''


def build_home():
    H = C.HOME
    body = f'''
<div class="curtain">
<section class="hero3 dark"><div class="hero3__frame"><div class="hero3__media">{hero_media()}</div></div>
<div class="hero3__mark" aria-hidden="true"><span class="hero3__l">Maar</span><span class="hero3__r">Studio</span><span class="hero3__c">Creativo</span></div>
<div class="wrap hero3__bottom"><h1>{H["h1_html"]}</h1><div class="hero3__cta"><a class="pill pill--light" href="/contacto/">{T["talk"]}</a><span class="hero3__cue">{T["scroll"]}</span></div></div></section>
<section class="welcome"><div class="wrap welcome__in">
<div class="welcome__title"><span>{T["welcome"]}</span><strong>Maar Studio Creativo</strong></div>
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
{home_reviews()}
{home_faq()}
{cta_html()}'''
    schemas = [org_schema(), person_schema(),
               {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE["url"] + "/#web", "name": SITE["name"],
                "url": SITE["url"] + "/", "inLanguage": i18n.HTML_LANG[LANG], "publisher": {"@id": ORG_ID}},
               faq_schema(H["faqs"])]
    write("/", layout("/", H["title"], H["description"], body, schemas, body_class="home"))


def build_landing(p):
    crumbs = [(T["nav_home"], "/")] + ([(T["nav_services"], "/#servicios")] if p.get("is_service") else []) + [(p["crumb"], p["path"])]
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
        prices = f'<section class="section" id="precios"><div class="wrap"><h2>{e(p.get("prices_title", T["prices"]))}</h2>{prices_html(p["prices"], p["prices_note"])}</div></section>'
    cases = ""
    if p.get("cases"):
        cases = (f'<section class="section" id="proyectos"><div class="wrap"><div class="head head--row"><div>{label(T["projects"])}<h2>{e(p["cases_title"])}</h2></div>'
                 f'<a class="link" href="/proyectos/">{T["see_all_projects"]}</a></div>' + project_cards(p["cases"]) + '</div></section>')
    related = ""
    if p.get("related"):
        related = f'<section class="section"><div class="wrap"><h2>{e(p.get("related_title", T["related"]))}</h2>{cards(p["related"], "grid--3")}</div></section>'
    if PREVIEW and p.get("video_slot"):
        hero_m = slot(p["video_slot"], "Foto vertical 4:5", ratio="4/5")
    else:
        hn = p.get("hero", p.get("og", "mar-fabregas-maar-studio"))
        hero_m = img(hn, p.get("hero_alt", p["h1"]), sizes="(min-width: 900px) 45vw, 100vw", eager=True)
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<div class="page-hero__grid"><div><span class="eyebrow">{e(p["eyebrow"])}</span><h1>{e(p["h1"])}</h1>
<p class="lead">{p["answer"]}</p>
<div class="btns"><a class="btn" href="/contacto/">{T["book"]}</a>{f'<a class="btn btn--ghost" href="#precios">{T["see_prices"]}</a>' if p.get("prices") else ''}</div></div>
<div class="page-hero__media">{hero_m}</div></div></div></section>
{"".join(secs)}
{prices}
{cases}
{steps_html() if not p.get("is_service") else ""}
{related}
{faq_html(p["faqs"])}
{cta_html(p.get("cta_title"), p.get("cta_text"))}'''
    schemas = [org_schema(), service_schema(p), crumbs_schema(crumbs), faq_schema(p["faqs"])]
    write(p["path"], layout(p["path"], p["title"], p["description"], body, schemas, og_image=p.get("og", "mar-fabregas-maar-studio")))


def build_projects():
    P = C.PROJECTS
    crumbs = [(T["nav_home"], "/"), (T["projects"], "/proyectos/")]
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<span class="eyebrow">{T["work"]}</span><h1>{e(P["h1"])}</h1><p class="lead">{e(P["lead"])}</p></div></section>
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
        others = [order[(i + j) % len(order)] for j in (1, 2, 3)]
        services = f'<p class="project-meta"><span>{T["what_we_did"]}</span>{e(c["services"][:1].upper() + c["services"][1:])}.</p>' if c["services"] else ""
        if c.get("challenge"):
            did = "".join(f"<li>{e(x)}</li>" for x in c["did"])
            story = (f'<div class="prose project-story"><h2>{T["challenge"]}</h2><p>{e(c["challenge"])}</p>'
                     f'<h2>{T["approach"]}</h2><p>{e(c["approach"])}</p></div>'
                     f'<div class="project-meta"><span>{T["what_we_did"]}</span><ul class="list">{did}</ul></div>')
        else:
            story = f'<div class="prose"><p>{c["text"]}</p></div>{services}'
        body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(cr)}<span class="eyebrow">{e(c["tag"])}</span><h1>{e(c["name"])}</h1><p class="lead">{e(c["tagline"])}</p></div></section>
<section class="section"><div class="wrap project-body">{story}</div>
{f'<div class="wrap"><div class="project-gallery">{gal}</div></div>' if gal else ""}</section>
<section class="section section--cream"><div class="wrap"><h2>{T["case_services"]}</h2>{cards(case_links(k), "grid--3")}</div></section>
<section class="section"><div class="wrap"><h2>{T["other_projects"]}</h2>{project_cards(others)}</div></section>
{cta_html()}'''
        desc = f"{c['name']}: {c['tagline']} {T['case_desc']}"
        work = {"@context": "https://schema.org", "@type": "CreativeWork", "name": f"{c['name']} · Maar Studio Creativo",
                "url": SITE["url"] + path, "description": c.get("challenge", c["tagline"]), "creator": {"@id": ORG_ID},
                "about": {"@type": "Organization", "name": c["name"]}, "locationCreated": {"@type": "Place", "name": "Mallorca"}}
        if c["photos"]:
            work["image"] = [f"{SITE['url']}/assets/img/{n}-1600.webp" for n, _ in c["photos"]]
        write(path, layout(path, f"{c['name']} · {T['case_title']}", desc, body, [work, crumbs_schema(cr)],
                           og_image=c["photos"][0][0] if c["photos"] else "mar-fabregas-maar-studio"))


def build_about():
    P = C.ABOUT_PAGE
    path = "/sobre-mar/"
    crumbs = [(T["nav_home"], "/"), (P["crumb"], path)]
    secs = "".join(f'<section class="section{" section--cream" if i % 2 == 0 else ""}"><div class="wrap prose"><h2>{e(t)}</h2>{h}</div></section>'
                   for i, (t, h) in enumerate(P["sections"]))
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<div class="page-hero__grid"><div><span class="eyebrow">{e(P["eyebrow"])}</span><h1>{e(P["h1"])}</h1>
<p class="lead">{e(P["lead"])}</p>
<div class="btns"><a class="btn" href="/contacto/">{T["book"]}</a><a class="btn btn--ghost" href="{SITE["linkedin"]}" rel="noopener">{T["mar_li"]}</a></div></div>
<div class="page-hero__media">{img("mar-fabregas-maar-studio", T["mar_alt"], sizes="(min-width: 900px) 45vw, 100vw", eager=True)}</div></div></div></section>
{secs}
{cta_html()}'''
    url = SITE["url"] + i18n.loc(path, LANG)
    profile = {"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "name": P["title"], "inLanguage": i18n.HTML_LANG[LANG],
               "mainEntity": person_schema()}
    write(path, layout(path, P["title"], P["description"], body, [profile, crumbs_schema(crumbs)]))


def build_contact():
    P = C.CONTACT
    opts = "".join(f"<option>{e(o)}</option>" for o in P["types"])
    booking = f'<a class="btn" href="{SITE["whatsapp"]}">{T["c_book_wa"]}</a>'
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html([(T["nav_home"], "/"), (T["nav_contact"], "/contacto/")])}<span class="eyebrow">{T["nav_contact"]}</span><h1>{e(P["h1"])}</h1><p class="lead">{e(P["lead"])}</p></div></section>
<section class="section"><div class="wrap split" style="align-items:start">
<div><h2>{T["c_tell"]}</h2>
<form class="form" action="/contacto/enviar.php" method="post">
<input type="hidden" name="lang" value="{LANG}">
<div><label for="f-nombre">{T["c_name"]}</label><input id="f-nombre" name="nombre" required autocomplete="name"></div>
<div><label for="f-negocio">{T["c_business"]}</label><input id="f-negocio" name="negocio" autocomplete="organization"></div>
<div><label for="f-tipo">{T["c_type"]}</label><select id="f-tipo" name="tipo">{opts}</select></div>
<div><label for="f-email">{T["c_email"]}</label><input id="f-email" type="email" name="email" required autocomplete="email"></div>
<div><label for="f-tel">{T["c_phone"]}</label><input id="f-tel" type="tel" name="telefono" autocomplete="tel"></div>
<div><label for="f-msg">{T["c_msg"]}</label><textarea id="f-msg" name="mensaje" required></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-web">{T["c_hp"]}</label><input id="f-web" name="web" tabindex="-1" autocomplete="off"></div>
<label class="check"><input type="checkbox" name="privacidad" required> <span>{T["c_accept"]}</span></label>
<div><button class="btn" type="submit">{T["c_send"]}</button></div>
<p class="note form__rgpd">{T["c_rgpd"].format(email=SITE["email"])}</p>
</form></div>
<div><h2>{T["book"]}</h2><p>{e(P["booking_text"])}</p><div class="btns">{booking}</div>
<h2 style="margin-top:3rem">{T["c_other"]}</h2><ul class="list">
<li>{T["c_wa"]}: <a href="{SITE["whatsapp"]}">{SITE["phone"]}</a></li>
<li>{T["c_tel"]}: <a href="tel:{SITE["phone"].replace(" ", "")}">{SITE["phone"]}</a></li>
<li>Email: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>
<li>Instagram: <a href="{SITE["instagram"]}" rel="noopener">@maarstudio__</a></li>
<li>{T["c_langs"]}</li></ul></div>
</div></section>'''
    write("/contacto/", layout("/contacto/", P["title"], P["description"], body,
                               [org_schema(), crumbs_schema([(T["nav_home"], "/"), (T["nav_contact"], "/contacto/")])]))
    ok = f'''<section class="page-hero"><div class="wrap"><h1>{T["ok_h1"]}</h1><p class="lead">{T["ok_p"].format(wa=SITE["whatsapp"])}</p><div class="btns"><a class="btn" href="/">{T["ok_btn"]}</a></div></div></section>'''
    write("/contacto/gracias/", layout("/contacto/gracias/", f"{T['ok_title']} · Maar Studio Creativo", T["ok_desc"], ok, [], noindex=True))
    ko = f'''<section class="page-hero"><div class="wrap"><h1>{T["ko_h1"]}</h1><p class="lead">{T["ko_p"].format(wa=SITE["whatsapp"], email=SITE["email"])}</p><div class="btns"><a class="btn" href="/contacto/">{T["ko_btn"]}</a></div></div></section>'''
    write("/contacto/error/", layout("/contacto/error/", f"{T['ko_title']} · Maar Studio Creativo", T["ko_desc"], ko, [], noindex=True))


MONTHS = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
          "ca": ["de gener", "de febrer", "de març", "d'abril", "de maig", "de juny", "de juliol", "d'agost", "de setembre", "d'octubre", "de novembre", "de desembre"],
          "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def nice_date(d):
    y, m, dd = (int(x) for x in d.split("-"))
    if LANG == "en":
        return f"{dd} {MONTHS['en'][m - 1]} {y}"
    return f"{dd} {MONTHS[LANG][m - 1]} de {y}" if LANG == "ca" else f"{dd} de {MONTHS['es'][m - 1]} de {y}"


def build_blog():
    B = C.BLOG
    cats = "".join(f"<li><strong>{e(n)}</strong> · {e(d)}</li>" for n, d in B["categories"])
    posts = ""
    if B["posts"]:
        items = "".join(
            f'<a class="card card--link post-card" href="{p["path"]}"><figure>{img(p["cover"], p["cover_alt"], sizes="(min-width: 900px) 33vw, 100vw")}</figure>'
            f'<span class="eyebrow">{e(p["category"])} · {nice_date(p["date"])}</span><h3>{e(p["h1"])}</h3><p>{e(p["description"])}</p>'
            f'<span class="more">{T["blog_read"]}</span></a>' for p in B["posts"])
        posts = f'<section class="section"><div class="wrap"><h2>{T["blog_latest"]}</h2><div class="grid grid--3">{items}</div></div></section>'
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html([(T["nav_home"], "/"), ("Blog", "/blog/")])}<span class="eyebrow">Blog</span><h1>{e(B["h1"])}</h1><p class="lead">{e(B["lead"])}</p></div></section>
{posts}<section class="section section--cream"><div class="wrap"><h2>{T["blog_find"]}</h2><ul class="list">{cats}</ul>
<p class="note">{T["blog_more"] if B["posts"] else T["blog_soon"]}</p></div></section>{cta_html()}'''
    # noindex mientras no haya artículos: una página vacía no aporta y puede restar.
    write("/blog/", layout("/blog/", B["title"], B["description"], body, [crumbs_schema([(T["nav_home"], "/"), ("Blog", "/blog/")])], noindex=not B["posts"]))
    for p in B["posts"]:
        build_post(p)


def build_post(p):
    crumbs = [(T["nav_home"], "/"), ("Blog", "/blog/"), (p["h1"], p["path"])]
    html_body = open(os.path.join(ROOT, "_build/blog", f'{p["file"]}.{LANG}.html'), encoding="utf-8").read()
    html_body = re.sub(r"\{\{IMG:([a-z0-9-]+)\|([^}]*)\}\}", lambda m: f"<figure>{img(m.group(1), html.unescape(m.group(2)), sizes='(min-width: 900px) 44rem, 100vw')}</figure>", html_body)
    body = f'''<section class="page-hero page-hero--post"><div class="wrap">{crumbs_html(crumbs)}<span class="eyebrow">{e(p["category"])} · <time datetime="{p["date"]}">{nice_date(p["date"])}</time></span><h1>{e(p["h1"])}</h1>
<p class="note">Mar Fàbregas · Maar Studio Creativo</p></div></section>
<article class="section article-sec"><div class="wrap"><figure class="article__cover">{img(p["cover"], p["cover_alt"], sizes="(min-width: 1100px) 1100px, 100vw", eager=True)}</figure>
<div class="article">{html_body}</div></div></article>
{cta_html()}'''
    url = SITE["url"] + i18n.loc(p["path"], LANG)
    post = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["h1"], "description": p["description"],
            "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "inLanguage": i18n.HTML_LANG[LANG],
            "mainEntityOfPage": url, "image": f'{SITE["url"]}/assets/img/{p["cover"]}-1600.webp',
            "author": {"@id": PERSON_ID}, "publisher": {"@id": ORG_ID}}
    write(p["path"], layout(p["path"], p["title"], p["description"], body, [post, crumbs_schema(crumbs), faq_schema(p["faqs"])], og_image=p["cover"]))


def build_legal():
    import re
    def fill(v, label):
        return e(v) if v else f'<mark class="pending">{label} {T["pending"]}</mark>'
    for fname in ("aviso-legal.html", "politica-privacidad.html", "politica-cookies.html"):
        folder = "_build/legal" if LANG == "es" else f"_build/legal/{LANG}"
        src = open(os.path.join(ROOT, folder, fname), encoding="utf-8").read()
        src = (src.replace("{TITULAR}", fill(C_ES.LEGAL["titular"], T["p_holder"]))
                  .replace("{NIF}", fill(C_ES.LEGAL["nif"], T["p_nif"])).replace("{DOMICILIO}", fill(C_ES.LEGAL["domicilio"], T["p_addr"])))
        on = [n for n, k in (("Google Analytics", "ga4_id"), ("Meta Pixel", "meta_pixel_id")) if SITE.get(k)]
        src = re.sub(r"<!-- SI_ACTIVAS -->(.*?)<!-- /SI_ACTIVAS -->", lambda m: m.group(1) if on else "", src, flags=re.S)
        src = re.sub(r"<!-- SI_INACTIVAS -->(.*?)<!-- /SI_INACTIVAS -->", lambda m: "" if on else m.group(1), src, flags=re.S)
        title, updated = re.match(r"<!-- (.*?) \| (.*?) -->", src).groups()
        inner = src.split("-->", 1)[1]
        body = (f'<section class="page-hero"><div class="wrap">{crumbs_html([(T["nav_home"], "/"), (title, "/" + fname)])}'
                f'<h1>{e(title)}</h1><p class="note">{e(updated)}</p></div></section>'
                f'<section class="section"><div class="wrap prose legal">{inner}</div></section>')
        write("/" + fname, layout("/" + fname, f"{title} · Maar Studio Creativo", f"{title} {T['legal_desc']}", body, [], noindex=True))


def build_404():
    body = '''<section class="page-hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Puede que la dirección haya cambiado. Estas son las páginas principales:</p>
<ul class="list"><li><a href="/">Inicio</a></li><li><a href="/restaurantes/">Marketing para restaurantes</a></li><li><a href="/hoteles-y-agroturismos/">Marketing para hoteles y agroturismos</a></li><li><a href="/contacto/">Contacto</a></li></ul></div></section>'''
    write("/404.html", layout("/404.html", "Página no encontrada · Maar Studio Creativo", "Página no encontrada.", body, [], noindex=True))


def build_sitemap(pages):
    alts = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{i18n.HTML_LANG[l]}" href="{SITE["url"]}{i18n.loc(p, l)}"/>' for l in i18n.LANGS) + \
        f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE["url"]}{p}"/>'
    # lastmod solo cambia cuando cambia la página; si no, se conserva la fecha anterior del sitemap
    prev = {}
    sm = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(sm):
        prev = dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", open(sm, encoding="utf-8").read()))

    def lastmod(path):
        u = SITE["url"] + path
        return TODAY if path in CHANGED or u not in prev else prev[u]
    urls = "".join(f"<url><loc>{SITE['url']}{i18n.loc(p, l)}</loc><lastmod>{lastmod(i18n.loc(p, l))}</lastmod>{alts(p)}</url>" for p in pages for l in i18n.LANGS)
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
    lines.append(f"- [Sobre Mar Fàbregas]({SITE['url']}/sobre-mar/): {C.ABOUT_PAGE['description']}")
    lines.append(f"- [Contacto]({SITE['url']}/contacto/): formulario, cita y WhatsApp")
    if C.BLOG["posts"]:
        lines += ["", "## Blog", ""] + [f"- [{p['h1']}]({SITE['url']}{p['path']}): {p['description']}" for p in C.BLOG["posts"]]
    lines += ["", "## Datos clave", ""]
    lines += [f"- {x}" for x in C.LLMS_FACTS]
    lines += ["", "## Otros idiomas", "",
              f"- English (en-GB): {SITE['url']}/en/",
              f"- Català: {SITE['url']}/ca/"]
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("   llms.txt")


def build_markdown():
    """Portada de cada idioma en Markdown; .htaccess la sirve solo a quien pide text/markdown."""
    for path in ("/", "/ca/", "/en/"):
        folder = os.path.join(ROOT, path.strip("/"))
        with open(os.path.join(folder, "index.html"), encoding="utf-8") as f:
            md = page_to_md(f.read(), SITE["url"], path)
        md += f"\n---\n\n{SITE['email']} · {SITE['phone']} · [llms.txt]({SITE['url']}/llms.txt)\n"
        with open(os.path.join(folder, "index.md"), "w", encoding="utf-8") as f:
            f.write(md)
        print(f"   {path}index.md")


if __name__ == "__main__":
    print("Generando páginas:")
    for LANG in i18n.LANGS:
        C, T = MODS[LANG], i18n.T[LANG]
        SITE = C.SITE
        build_home()
        for p in C.LANDINGS:
            build_landing(p)
        build_projects()
        build_about()
        build_contact()
        build_blog()
        build_legal()
        if LANG == "es":
            build_404()
    LANG, C, T = "es", C_ES, i18n.T["es"]
    SITE = C.SITE
    indexable = ["/"] + [p["path"] for p in C.LANDINGS] + ["/proyectos/"] + [f"/proyectos/{k}/" for k in C.PROJECTS["order"]] + ["/sobre-mar/", "/contacto/"] + (["/blog/"] + [p["path"] for p in C.BLOG["posts"]] if C.BLOG["posts"] else [])
    if not PREVIEW:
        build_sitemap(indexable)
        build_llms()
        build_markdown()
