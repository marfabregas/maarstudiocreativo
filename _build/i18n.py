# -*- coding: utf-8 -*-
"""Idiomas de la web: castellano (raíz), catalán (/ca/) e inglés británico (/en/).

Las páginas se escriben siempre con la ruta en castellano; loc() la traduce a la ruta de cada idioma.
"""
import re

LANGS = ["es", "ca", "en"]
HTML_LANG = {"es": "es", "ca": "ca", "en": "en-GB"}
OG_LOCALE = {"es": "es_ES", "ca": "ca_ES", "en": "en_GB"}
LANG_NAME = {"es": "Castellano", "ca": "Català", "en": "English"}
LANG_SHORT = {"es": "ES", "ca": "CA", "en": "EN"}
PREFIX = {"es": "", "ca": "/ca", "en": "/en"}

# Ruta en castellano -> ruta en cada idioma (por prefijo; lo que sigue se conserva, p. ej. /proyectos/burc/)
SLUGS = {
    "ca": {
        "/restaurantes/": "/ca/restaurants/",
        "/hoteles-y-agroturismos/": "/ca/hotels-i-agroturismes/",
        "/redes-sociales-contenido-influencers/": "/ca/xarxes-socials-contingut-influencers/",
        "/publicidad-online/": "/ca/publicitat-online/",
        "/seo-local/": "/ca/seo-local/",
        "/proyectos/": "/ca/projectes/",
        "/sobre-mar/": "/ca/sobre-mar/",
        "/contacto/gracias/": "/ca/contacte/gracies/",
        "/contacto/error/": "/ca/contacte/error/",
        "/contacto/": "/ca/contacte/",
        "/blog/hoteles-mallorca-temporada-baja/": "/ca/blog/hotels-mallorca-temporada-baixa/",
        "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/": "/ca/blog/com-triar-agencia-marqueting-restaurants-hotels-mallorca/",
        "/blog/restaurantes-google-maps-mallorca/": "/ca/blog/restaurants-google-maps-mallorca/",
        "/blog/": "/ca/blog/",
        "/aviso-legal.html": "/ca/avis-legal.html",
        "/politica-privacidad.html": "/ca/politica-privacitat.html",
        "/politica-cookies.html": "/ca/politica-cookies.html",
    },
    "en": {
        "/restaurantes/": "/en/restaurants/",
        "/hoteles-y-agroturismos/": "/en/hotels-and-agroturismos/",
        "/redes-sociales-contenido-influencers/": "/en/social-media-content-influencers/",
        "/publicidad-online/": "/en/online-advertising/",
        "/seo-local/": "/en/local-seo/",
        "/proyectos/": "/en/projects/",
        "/sobre-mar/": "/en/about-mar/",
        "/contacto/gracias/": "/en/contact/thank-you/",
        "/contacto/error/": "/en/contact/error/",
        "/contacto/": "/en/contact/",
        "/blog/hoteles-mallorca-temporada-baja/": "/en/blog/mallorca-hotels-low-season/",
        "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/": "/en/blog/choosing-marketing-agency-restaurants-hotels-mallorca/",
        "/blog/restaurantes-google-maps-mallorca/": "/en/blog/restaurants-google-maps-mallorca/",
        "/blog/": "/en/blog/",
        "/aviso-legal.html": "/en/legal-notice.html",
        "/politica-privacidad.html": "/en/privacy-policy.html",
        "/politica-cookies.html": "/en/cookie-policy.html",
    },
}


def loc(path, lang):
    """Ruta en castellano -> ruta en el idioma indicado. Deja igual assets, PHP y rutas desconocidas."""
    if lang == "es" or not path.startswith("/") or path.startswith("//"):
        return path
    p, frag = (path.split("#", 1) + [""])[:2]
    frag = "#" + frag if "#" in path else ""
    if p.startswith("/assets/") or p.endswith(".php"):
        return path
    if p == "/" or p == "":
        return PREFIX[lang] + "/" + frag
    for k in sorted(SLUGS[lang], key=len, reverse=True):
        if p.startswith(k):
            return SLUGS[lang][k] + p[len(k):] + frag
    return path


SITE_URL = "https://maarstudiocreativo.com"
# Marcas para enlaces que ya están en su idioma y no deben traducirse otra vez
SITE_URL_TOKEN = "@@SITEURL@@"
PATH_TOKEN = "@@PATH@@"


def localize_html(text, lang):
    """Traduce enlaces internos y URL absolutas del propio dominio al idioma de la página."""
    if lang == "es":
        return text
    text = re.sub(r'(href|action)="(/[^"]*)"', lambda m: f'{m.group(1)}="{loc(m.group(2), lang)}"', text)
    text = re.sub(re.escape(SITE_URL) + r'(/[^"\s<)\\]*)',
                  lambda m: SITE_URL + (m.group(1) if m.group(1).startswith("/#") else loc(m.group(1), lang)), text)
    return text


# ---------------- Textos de la interfaz ----------------
T = {
"es": {
    "ck_aria": "Preferencias de cookies", "ck_title": "Cookies", "ck_text": "Usamos cookies propias y de terceros para analizar las visitas y medir nuestras campañas, solo si nos das permiso. Puedes aceptarlas, rechazarlas o elegir cuáles.",
    "ck_policy": "Política de cookies", "ck_accept": "Aceptar", "ck_reject": "Rechazar", "ck_config": "Configurar", "ck_save": "Guardar selección",
    "ck_nec": "Necesarias", "ck_nec_d": "Guardan tu elección. Siempre activas.", "ck_an": "Análisis", "ck_an_d": "Google Analytics: cómo se usa la web, de forma agregada.",
    "ck_mk": "Publicidad", "ck_mk_d": "Meta Pixel: medir y mejorar nuestras campañas en Instagram y Facebook.", "ck_open": "Configurar cookies",
    "since": "Desde", "based": "En Mallorca", "skip": "Saltar al contenido", "home_aria": "Maar Studio Creativo, inicio", "nav_aria": "Principal",
    "nav_home": "Inicio", "nav_rest": "Restaurantes", "nav_hotels": "Hoteles", "nav_hotels_long": "Hoteles y agroturismos",
    "nav_services": "Servicios", "nav_projects": "Proyectos", "nav_about": "Sobre Mar", "about_more": "Conoce a Mar", "nav_contact": "Contacto", "menu": "Menú", "close": "Cerrar",
    "lbl_services": "(servicios)", "lbl_contact": "(contacto)", "lbl_pages": "(páginas)", "lbl_social": "(redes)", "lbl_legal": "(legal)",
    "lbl_lang": "(idioma)", "prev": "Anterior", "next": "Siguiente", "lang_aria": "Idioma",
    "where": "Mallorca, Illes Balears", "legal": "Aviso legal", "privacy": "Privacidad", "cookies": "Cookies",
    "rights": "Todos los derechos reservados", "top": "↑ Volver arriba", "wa_write": "Escríbenos por WhatsApp",
    "faq": "Preguntas frecuentes", "book": "Agenda una llamada", "see_service": "Ver servicio", "see_more": "Ver más",
    "how": "Cómo trabajamos", "from": "desde", "crumbs": "Migas de pan", "prices": "Precios", "see_prices": "Ver precios",
    "projects": "Proyectos", "see_all": "Ver algunos", "see_all_projects": "Ver más proyectos", "related": "También te puede interesar",
    "why_title": "¿Por qué Maar Studio Creativo?", "social_eyebrow": "Redes", "see_ig": "Ver Instagram", "services": "Servicios",
    "for_whom": "Para quién trabajamos", "specialists": "Especialistas en hostelería", "trusted": "Han confiado en nosotros",
    "clients_aria": "Clientes de Maar Studio Creativo", "mar_alt": "Mar Fàbregas, periodista y fundadora de Maar Studio Creativo",
    "mar_role": "Periodista y fundadora", "mar_li": "Mar Fàbregas en LinkedIn", "talk": "Hablemos", "scroll": "Desliza", "welcome": "Bienvenida a",
    "work": "Trabajo", "what_we_did": "Qué hicimos", "challenge": "El reto", "approach": "La estrategia", "case_services": "Servicios de este proyecto", "other_projects": "Otros proyectos",
    "case_desc": "Proyecto de Maar Studio Creativo en Mallorca.", "case_title": "Proyecto de Maar Studio Creativo",
    "cl_rest_t": "Marketing para restaurantes", "cl_rest": "Cómo ayudamos a restaurantes de Mallorca a llenar mesas todo el año.",
    "cl_social_t": "Redes sociales y contenido", "cl_social": "Fotos, vídeos y gestión de redes con fotógrafos y videógrafos para cada proyecto.",
    "cl_ads_t": "Publicidad online", "cl_ads": "Campañas en Meta Ads y Google Ads orientadas a reservas y visitas.",
    "cl_seo_t": "SEO local", "cl_seo": "Para que te encuentren en Google, en Google Maps y en las respuestas de la IA.",
    "c_tell": "Cuéntanos tu proyecto", "c_name": "Nombre", "c_business": "Negocio", "c_type": "Tipo de negocio", "c_email": "Email",
    "c_phone": "Teléfono (opcional)", "c_msg": "¿En qué te podemos ayudar?", "c_hp": "No rellenar",
    "c_accept": 'He leído y acepto la <a href="/politica-privacidad.html">política de privacidad</a>.', "c_send": "Enviar",
    "c_rgpd": ('<strong>Información básica sobre protección de datos.</strong> Responsable: Maar Studio Creativo. Finalidad: responder a tu consulta y, si lo pides, '
               'enviarte un presupuesto. Legitimación: tu consentimiento. Destinatarios: no se ceden datos a terceros salvo obligación legal. Derechos: acceso, '
               'rectificación, supresión y otros, escribiendo a {email}. Más información en la <a href="/politica-privacidad.html">política de privacidad</a>.'),
    "c_book_btn": "Ver disponibilidad y reservar", "c_book_wa": "Pídenos una cita por WhatsApp", "c_other": "Otras formas de contacto",
    "c_wa": "WhatsApp", "c_tel": "Teléfono", "c_langs": "Trabajamos en toda Mallorca, en castellano, catalán e inglés, y con traductores profesionales para otros idiomas.",
    "ok_h1": "Gracias, hemos recibido tu mensaje", "ok_p": 'Te respondemos en uno o dos días laborables. Si es urgente, escríbenos por <a href="{wa}">WhatsApp</a>.',
    "ok_btn": "Volver al inicio", "ok_title": "Gracias", "ok_desc": "Mensaje recibido.",
    "ko_h1": "No hemos podido enviar tu mensaje",
    "ko_p": 'Revisa que hayas rellenado los campos obligatorios o escríbenos directamente por <a href="{wa}">WhatsApp</a> o a <a href="mailto:{email}">{email}</a>.',
    "ko_btn": "Volver al formulario", "ko_title": "Error", "ko_desc": "No se pudo enviar el mensaje.",
    "blog_find": "Lo que vas a encontrar aquí", "blog_latest": "Últimos artículos", "blog_read": "Leer artículo", "blog_more": "Pronto publicaremos más artículos.", "blog_soon": "Estamos preparando los primeros artículos.",
    "pending": "pendiente", "p_holder": "Nombre completo del titular", "p_nif": "NIF", "p_addr": "Domicilio", "legal_desc": "de maarstudiocreativo.com.",
    "job": "Fundadora y directora de Maar Studio Creativo",
    "catalog": "Servicios de marketing para hostelería", "knows": ["Marketing para restaurantes", "Marketing hotelero", "Gestión de redes sociales", "Creación de contenido", "Meta Ads", "Google Ads",
              "SEO local", "Marketing de influencers", "Relaciones con la prensa"],
    "audience": "Restaurantes, hoteles y agroturismos",
},
"ca": {
    "ck_aria": "Preferències de galetes", "ck_title": "Galetes", "ck_text": "Utilitzam galetes pròpies i de tercers per analitzar les visites i mesurar les nostres campanyes, només si ens dones permís. Pots acceptar-les, rebutjar-les o triar quines.",
    "ck_policy": "Política de galetes", "ck_accept": "Accepta", "ck_reject": "Rebutja", "ck_config": "Configura", "ck_save": "Desa la selecció",
    "ck_nec": "Necessàries", "ck_nec_d": "Desen la teva elecció. Sempre actives.", "ck_an": "Anàlisi", "ck_an_d": "Google Analytics: com s'utilitza la web, de manera agregada.",
    "ck_mk": "Publicitat", "ck_mk_d": "Meta Pixel: mesurar i millorar les nostres campanyes a Instagram i Facebook.", "ck_open": "Configura les galetes",
    "since": "Des de", "based": "A Mallorca", "skip": "Salta al contingut", "home_aria": "Maar Studio Creativo, inici", "nav_aria": "Principal",
    "nav_home": "Inici", "nav_rest": "Restaurants", "nav_hotels": "Hotels", "nav_hotels_long": "Hotels i agroturismes",
    "nav_services": "Serveis", "nav_projects": "Projectes", "nav_about": "Sobre la Mar", "about_more": "Coneix la Mar", "nav_contact": "Contacte", "menu": "Menú", "close": "Tanca",
    "lbl_services": "(serveis)", "lbl_contact": "(contacte)", "lbl_pages": "(pàgines)", "lbl_social": "(xarxes)", "lbl_legal": "(legal)",
    "lbl_lang": "(idioma)", "prev": "Anterior", "next": "Següent", "lang_aria": "Idioma",
    "where": "Mallorca, Illes Balears", "legal": "Avís legal", "privacy": "Privadesa", "cookies": "Galetes",
    "rights": "Tots els drets reservats", "top": "↑ Torna a dalt", "wa_write": "Escriu-nos per WhatsApp",
    "faq": "Preguntes freqüents", "book": "Reserva una trucada", "see_service": "Veure el servei", "see_more": "Veure més",
    "how": "Com treballam", "from": "des de", "crumbs": "Ruta de navegació", "prices": "Preus", "see_prices": "Veure preus",
    "projects": "Projectes", "see_all": "Veure'n alguns", "see_all_projects": "Veure més projectes", "related": "També et pot interessar",
    "why_title": "Per què Maar Studio Creativo?", "social_eyebrow": "Xarxes", "see_ig": "Veure Instagram", "services": "Serveis",
    "for_whom": "Per a qui treballam", "specialists": "Especialistes en hostaleria", "trusted": "Han confiat en nosaltres",
    "clients_aria": "Clients de Maar Studio Creativo", "mar_alt": "Mar Fàbregas, periodista i fundadora de Maar Studio Creativo",
    "mar_role": "Periodista i fundadora", "mar_li": "Mar Fàbregas a LinkedIn", "talk": "Parlem", "scroll": "Llisca", "welcome": "Benvinguts a",
    "work": "Feina", "what_we_did": "Què hem fet", "challenge": "El repte", "approach": "L'estratègia", "case_services": "Serveis d'aquest projecte", "other_projects": "Altres projectes",
    "case_desc": "Projecte de Maar Studio Creativo a Mallorca.", "case_title": "Projecte de Maar Studio Creativo",
    "cl_rest_t": "Màrqueting per a restaurants", "cl_rest": "Com ajudam els restaurants de Mallorca a omplir taules tot l'any.",
    "cl_social_t": "Xarxes socials i contingut", "cl_social": "Fotos, vídeos i gestió de xarxes amb fotògrafs i videògrafs per a cada projecte.",
    "cl_ads_t": "Publicitat online", "cl_ads": "Campanyes a Meta Ads i Google Ads orientades a reserves i visites.",
    "cl_seo_t": "SEO local", "cl_seo": "Perquè et trobin a Google, a Google Maps i a les respostes de la IA.",
    "c_tell": "Explica'ns el teu projecte", "c_name": "Nom", "c_business": "Negoci", "c_type": "Tipus de negoci", "c_email": "Correu electrònic",
    "c_phone": "Telèfon (opcional)", "c_msg": "En què et podem ajudar?", "c_hp": "No ho emplenis",
    "c_accept": 'He llegit i accept la <a href="/politica-privacidad.html">política de privadesa</a>.', "c_send": "Envia",
    "c_rgpd": ('<strong>Informació bàsica sobre protecció de dades.</strong> Responsable: Maar Studio Creativo. Finalitat: respondre la teva consulta i, si ho demanes, '
               'enviar-te un pressupost. Legitimació: el teu consentiment. Destinataris: no se cedeixen dades a tercers excepte per obligació legal. Drets: accés, '
               'rectificació, supressió i altres, escrivint a {email}. Més informació a la <a href="/politica-privacidad.html">política de privadesa</a>.'),
    "c_book_btn": "Veure disponibilitat i reservar", "c_book_wa": "Demana'ns una cita per WhatsApp", "c_other": "Altres maneres de contactar",
    "c_wa": "WhatsApp", "c_tel": "Telèfon", "c_langs": "Treballam a tota Mallorca, en català, castellà i anglès, i amb traductors professionals per a altres idiomes.",
    "ok_h1": "Gràcies, hem rebut el teu missatge", "ok_p": 'Et responem en un o dos dies feiners. Si és urgent, escriu-nos per <a href="{wa}">WhatsApp</a>.',
    "ok_btn": "Torna a l'inici", "ok_title": "Gràcies", "ok_desc": "Missatge rebut.",
    "ko_h1": "No hem pogut enviar el teu missatge",
    "ko_p": 'Revisa que hagis emplenat els camps obligatoris o escriu-nos directament per <a href="{wa}">WhatsApp</a> o a <a href="mailto:{email}">{email}</a>.',
    "ko_btn": "Torna al formulari", "ko_title": "Error", "ko_desc": "No s'ha pogut enviar el missatge.",
    "blog_find": "Què hi trobaràs", "blog_latest": "Darrers articles", "blog_read": "Llegir l'article", "blog_more": "Aviat publicarem més articles.", "blog_soon": "Estam preparant els primers articles.",
    "pending": "pendent", "p_holder": "Nom complet del titular", "p_nif": "NIF", "p_addr": "Domicili", "legal_desc": "de maarstudiocreativo.com.",
    "job": "Fundadora i directora de Maar Studio Creativo",
    "catalog": "Serveis de màrqueting per a hostaleria", "knows": ["Màrqueting per a restaurants", "Màrqueting hoteler", "Gestió de xarxes socials", "Creació de contingut", "Meta Ads", "Google Ads",
              "SEO local", "Màrqueting d'influencers", "Relacions amb la premsa"],
    "audience": "Restaurants, hotels i agroturismes",
},
"en": {
    "ck_aria": "Cookie preferences", "ck_title": "Cookies", "ck_text": "We use our own and third-party cookies to analyse visits and measure our campaigns, only with your permission. You can accept them, reject them or choose which ones.",
    "ck_policy": "Cookie policy", "ck_accept": "Accept", "ck_reject": "Reject", "ck_config": "Settings", "ck_save": "Save my choice",
    "ck_nec": "Necessary", "ck_nec_d": "They store your choice. Always on.", "ck_an": "Analytics", "ck_an_d": "Google Analytics: how the website is used, in aggregate.",
    "ck_mk": "Advertising", "ck_mk_d": "Meta Pixel: measuring and improving our campaigns on Instagram and Facebook.", "ck_open": "Cookie settings",
    "since": "Since", "based": "In Mallorca", "skip": "Skip to content", "home_aria": "Maar Studio Creativo, home", "nav_aria": "Main",
    "nav_home": "Home", "nav_rest": "Restaurants", "nav_hotels": "Hotels", "nav_hotels_long": "Hotels and agroturismos",
    "nav_services": "Services", "nav_projects": "Projects", "nav_about": "About Mar", "about_more": "Meet Mar", "nav_contact": "Contact", "menu": "Menu", "close": "Close",
    "lbl_services": "(services)", "lbl_contact": "(contact)", "lbl_pages": "(pages)", "lbl_social": "(social)", "lbl_legal": "(legal)",
    "lbl_lang": "(language)", "prev": "Previous", "next": "Next", "lang_aria": "Language",
    "where": "Mallorca, Balearic Islands", "legal": "Legal notice", "privacy": "Privacy", "cookies": "Cookies",
    "rights": "All rights reserved", "top": "↑ Back to top", "wa_write": "Message us on WhatsApp",
    "faq": "Frequently asked questions", "book": "Book a call", "see_service": "View service", "see_more": "Find out more",
    "how": "How we work", "from": "from", "crumbs": "Breadcrumb", "prices": "Prices", "see_prices": "See prices",
    "projects": "Projects", "see_all": "See some of our work", "see_all_projects": "See more projects", "related": "You may also be interested in",
    "why_title": "Why Maar Studio Creativo?", "social_eyebrow": "Social", "see_ig": "View Instagram", "services": "Services",
    "for_whom": "Who we work with", "specialists": "Hospitality specialists", "trusted": "They have trusted us",
    "clients_aria": "Maar Studio Creativo clients", "mar_alt": "Mar Fàbregas, journalist and founder of Maar Studio Creativo",
    "mar_role": "Journalist and founder", "mar_li": "Mar Fàbregas on LinkedIn", "talk": "Let's talk", "scroll": "Scroll", "welcome": "Welcome to",
    "work": "Work", "what_we_did": "What we did", "challenge": "The challenge", "approach": "Our approach", "case_services": "Services in this project", "other_projects": "Other projects",
    "case_desc": "A Maar Studio Creativo project in Mallorca.", "case_title": "Maar Studio Creativo project",
    "cl_rest_t": "Restaurant marketing", "cl_rest": "How we help Mallorca restaurants fill tables all year round.",
    "cl_social_t": "Social media and content", "cl_social": "Photos, videos and social media management, with photographers and videographers for every project.",
    "cl_ads_t": "Online advertising", "cl_ads": "Meta Ads and Google Ads campaigns focused on bookings and visits.",
    "cl_seo_t": "Local SEO", "cl_seo": "So people find you on Google, Google Maps and in AI answers.",
    "c_tell": "Tell us about your project", "c_name": "Name", "c_business": "Business", "c_type": "Type of business", "c_email": "Email",
    "c_phone": "Phone (optional)", "c_msg": "How can we help?", "c_hp": "Leave blank",
    "c_accept": 'I have read and accept the <a href="/politica-privacidad.html">privacy policy</a>.', "c_send": "Send",
    "c_rgpd": ('<strong>Basic data protection information.</strong> Controller: Maar Studio Creativo. Purpose: to answer your enquiry and, if you ask, '
               'send you a quote. Legal basis: your consent. Recipients: data is not shared with third parties unless required by law. Rights: access, '
               'rectification, erasure and others, by writing to {email}. More information in our <a href="/politica-privacidad.html">privacy policy</a>.'),
    "c_book_btn": "Check availability and book", "c_book_wa": "Ask for an appointment on WhatsApp", "c_other": "Other ways to get in touch",
    "c_wa": "WhatsApp", "c_tel": "Phone", "c_langs": "We work across Mallorca, in English, Spanish and Catalan, and with professional translators for other languages.",
    "ok_h1": "Thank you, we have received your message", "ok_p": 'We will reply within one or two working days. If it is urgent, message us on <a href="{wa}">WhatsApp</a>.',
    "ok_btn": "Back to the home page", "ok_title": "Thank you", "ok_desc": "Message received.",
    "ko_h1": "We could not send your message",
    "ko_p": 'Please check that you have filled in the required fields, or message us directly on <a href="{wa}">WhatsApp</a> or at <a href="mailto:{email}">{email}</a>.',
    "ko_btn": "Back to the form", "ko_title": "Error", "ko_desc": "The message could not be sent.",
    "blog_find": "What you will find here", "blog_latest": "Latest articles", "blog_read": "Read article", "blog_more": "More articles coming soon.", "blog_soon": "We are preparing our first articles.",
    "pending": "pending", "p_holder": "Full name of the owner", "p_nif": "Tax ID (NIF)", "p_addr": "Address", "legal_desc": "of maarstudiocreativo.com.",
    "job": "Founder and director of Maar Studio Creativo",
    "catalog": "Hospitality marketing services", "knows": ["Restaurant marketing", "Hotel marketing", "Social media management", "Content creation", "Meta Ads", "Google Ads",
              "Local SEO", "Influencer marketing", "Press relations"],
    "audience": "Restaurants, hotels and agroturismos",
},
}
