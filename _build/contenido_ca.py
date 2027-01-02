# -*- coding: utf-8 -*-
"""Textos de la web en català. Els enllaços conserven les rutes en castellà: el generador les converteix en rutes /ca/."""
from contenido import (P_REDES, P_SESION, P_INFLUENCERS, P_ADS, P_SEO_MES, P_SEO_PUESTA, LEGAL)  # noqa: F401
import contenido as _es

SITE = dict(_es.SITE, whatsapp="https://wa.me/34608463878?text=Hola%2C%20m%27agradaria%20parlar%20del%20meu%20projecte%20amb%20Maar%20Studio%20Creativo")

NAV_SERVICES = [
    ("/redes-sociales-contenido-influencers/#redes", "Gestió de xarxes socials"),
    ("/redes-sociales-contenido-influencers/#contenido", "Creació de contingut"),
    ("/publicidad-online/", "Meta Ads i Google Ads"),
    ("/seo-local/", "SEO"),
]

CTA = {
    "title": "Treballem junts",
    "text": "Treballam amb un nombre limitat de projectes per dedicar a cadascun el temps que es mereix.",
}

ABOUT = {
    "title": "Una periodista darrere de cada projecte",
    "html": ("<p>Maar Studio Creativo neix de la il·lusió de Mar Fàbregas, periodista de formació. Abans de fundar l'estudi, "
             "va treballar als departaments de màrqueting d'hotels de luxe, com el St. Regis Mardavall Mallorca Resort, i per a marques com Puro Group. "
             "Coneix el sector des de dins: com es decideix, com es reserva i què necessita cada temporada.</p>"
             "<p>Aquesta mirada de periodista és la base de l'estudi: trobar la història de cada negoci i explicar-la bé, "
             "en el canal adequat i en l'idioma de cada client. Per això treballam amb una agenda limitada "
             "i ens implicam en tot el que necessita cada projecte, des que algú descobreix el restaurant o l'hotel fins que reserva i hi torna.</p>"),
    "schema": "Periodista i fundadora de Maar Studio Creativo, agència de màrqueting per a restaurants i hotels a Mallorca. Abans va treballar als departaments de màrqueting d'hotels de luxe, com el St. Regis Mardavall Mallorca Resort, i per a marques com Puro Group.",
}

CASES = {
    "mallorca-restaurant-week": {
        "name": "Mallorca Restaurant Week", "tag": "Restauració · Els millors restaurants de Mallorca",
        "tagline": "Una de les grans trobades gastronòmiques de l'illa, amb una selecció dels restaurants més destacats de Mallorca.",
        "text": "Per a l'edició de 2026 vàrem gestionar tota la presència digital: estratègia a les xarxes socials i planificació i gestió de campanyes a Meta Ads. Una comunicació pensada per ampliar l'abast de l'esdeveniment i acostar cada restaurant participant al seu públic.",
        "services": "estratègia de xarxes socials, gestió de xarxes i Meta Ads",
        "photos": [("mallorca-restaurant-week-vieira", "Vieira emplatada en un restaurant de Mallorca Restaurant Week"),
                   ("mallorca-restaurant-week-plato", "Plat de peix cru amb salsa groga a Mallorca Restaurant Week"),
                   ("mallorca-restaurant-week-restaurante", "Interior d'un restaurant participant a Mallorca Restaurant Week 2026")],
    },
    "kno-ma": {
        "name": "Kno-ma", "tag": "Restauració · Barra omakase",
        "tagline": "L'única barra omakase de Mallorca.",
        "text": "Gestionam les seves xarxes socials i cream el seu contingut, amb una mirada que transmet la precisió i la intimitat d'una experiència omakase: pocs seients, el xef al davant i cada peça explicada com un moment únic.",
        "services": "gestió de xarxes socials i creació de contingut",
        "photos": [("kno-ma-nigiri-caviar", "Nigiri de tonyina amb caviar a Kno-ma, barra omakase a Mallorca"),
                   ("kno-ma-barra-omakase", "Xef a la barra omakase de Kno-ma a Mallorca"),
                   ("kno-ma-atun-toro", "Detall de tonyina toro a Kno-ma, omakase a Mallorca"),
                   ("kno-ma-nigiri", "Nigiri servit sobre pedra a Kno-ma")],
    },
    "izakaya": {
        "name": "Izakaya", "tag": "Restauració · Alta cuina japonesa a Palma",
        "tagline": "Alta gastronomia japonesa al cor de Palma.",
        "text": "Vàrem crear un univers de contingut que transmet l'experiència d'Izakaya amb una mirada acurada i sensorial: no només els plats, sinó el caràcter, el ritme i la personalitat del restaurant abans del primer mos.",
        "services": "creació de contingut de foto i vídeo per a xarxes",
        "photos": [("izakaya-palma-cena", "Clienta sopant al restaurant Izakaya de Palma"),
                   ("izakaya-palma-tataki-atun", "Tataki de tonyina del restaurant japonès Izakaya de Palma"),
                   ("izakaya-palma-restaurante", "Menjador del restaurant japonès Izakaya de Palma"),
                   ("izakaya-palma-coctel", "Còctel d'autor a la barra d'Izakaya Palma")],
    },
    "capitan-hook": {
        "name": "Capitan Hook", "tag": "Restauració · Davant la mar",
        "tagline": "Gastronomia amb la mar com a teló de fons.",
        "text": "Vàrem desenvolupar l'estratègia de xarxes socials, vàrem crear el contingut i vàrem gestionar les campanyes de Meta Ads durant la temporada, per construir una presència digital sòlida i arribar tant al turista com al client local.",
        "services": "estratègia i gestió de xarxes, creació de contingut i Meta Ads",
        "photos": [("capitan-hook-ensalada", "Amanida i copa de vi blanc a Capitan Hook, Mallorca"),
                   ("capitan-hook-aperol-terraza", "Amigues brindant amb Aperol a la terrassa de Capitan Hook, Mallorca"),
                   ("capitan-hook-wrap", "Wrap acabat de servir a Capitan Hook"),
                   ("capitan-hook-terraza-mar", "Clienta amb capell dinant a la terrassa de Capitan Hook vora la mar")],
    },
    "burc": {
        "name": "Burc", "tag": "Restauració · Temporada d'estiu",
        "tagline": "On la gastronomia i l'estiu es troben.",
        "text": "Vàrem gestionar la seva presència a les xarxes socials durant la temporada d'estiu, amb contingut propi i campanyes de Meta Ads per ampliar-ne l'abast i reforçar la seva presència digital.",
        "services": "gestió de xarxes, creació de contingut i Meta Ads",
        "photos": [("burc-mallorca-nachos", "Clienta tastant uns nachos a Burc"),
                   ("burc-mallorca-alitas", "Clienta menjant aletes al restaurant Burc, Mallorca"),
                   ("burc-mallorca-mesa", "Taula per compartir amb aletes, nachos i gyozas a Burc"),
                   ("burc-mallorca-bocadillo", "Entrepà amb ceba cruixent i còctel a Burc")],
    },
    "yaa-yogurt": {
        "name": "Yaa Yogurt", "tag": "Restauració · Iogurt gelat",
        "tagline": "Color, fruita i estiu a cada tarrina.",
        "text": "Vàrem crear el contingut fotogràfic per a la seva web i la seva carta: producte, color i moments d'estiu vora la mar, amb imatges pensades per obrir la gana a primera vista.",
        "services": "creació de contingut per a web i carta",
        "photos": [("yaa-yogurt-copas", "Dues tarrines de iogurt gelat de Yaa Yogurt amb fruita i núvols"),
                   ("yaa-yogurt-frozen", "Al·lota menjant iogurt gelat de Yaa Yogurt"),
                   ("yaa-yogurt-amigas-mar", "Amigues amb batuts de Yaa Yogurt a les roques vora la mar a Mallorca"),
                   ("yaa-yogurt-cucurucho", "Al·lota amb un cucurutxo de Yaa Yogurt")],
    },
    "the-battle-of-stars": {
        "name": "The Battle of Stars", "tag": "Esdeveniment esportiu · Golf solidari",
        "tagline": "Quan l'esport s'uneix per una cosa més gran.",
        "text": "Vàrem desenvolupar i gestionar la comunicació digital abans, durant i després del torneig, amb una narrativa de contingut que va traslladar l'energia de l'esdeveniment a les xarxes i va donar visibilitat a la lluita contra l'ELA i l'esclerosi múltiple.",
        "services": "comunicació digital, creació de contingut i gestió de xarxes",
        "photos": [("the-battle-of-stars-rafa-nadal", "Rafa Nadal al green durant The Battle of Stars a Mallorca"),
                   ("the-battle-of-stars-luis-milla", "Luis Milla a The Battle of Stars, torneig solidari de golf"),
                   ("the-battle-of-stars-golf-equipo", "Abdón i altres participants celebrant al green de The Battle of Stars"),
                   ("the-battle-of-stars-campo-son-servera", "Buggy al camp de golf de Son Servera durant The Battle of Stars")],
    },
}

PROJECTS = {
    "title": "Projectes de màrqueting per a restaurants i hotels a Mallorca | Maar Studio Creativo",
    "description": "Projectes de contingut, xarxes socials i Meta Ads de Maar Studio Creativo per a restaurants, esdeveniments i marques de Mallorca.",
    "h1": "Projectes",
    "lead": "Restaurants, esdeveniments i marques de Mallorca amb què hem treballat. Cada projecte, amb una història i un objectiu diferents.",
    "order": _es.PROJECTS["order"],
}

HOME = {
    "title": "Agència de màrqueting per a restaurants i hotels a Mallorca | Maar Studio Creativo",
    "description": "Agència de màrqueting per a restaurants i hotels a Mallorca. Contingut, xarxes socials, Meta Ads, Google Ads, SEO local i influencers, amb una periodista al capdavant.",
    "slogan": "Agència de màrqueting per a restaurants i hotels a Mallorca",
    "h1_html": "Agència de màrqueting per a restaurants i hotels a Mallorca",
    "poster": "mallorca-restaurant-week-palma-catedral",
    "poster_alt": "Dona amb una copa de vi davant la Seu de Palma, Mallorca",
    "answer": ("<strong>Maar Studio Creativo</strong> és una agència de màrqueting per a restaurants i hotels a Mallorca. "
               "Treballam amb restaurants, hotels i agroturismes: contingut, xarxes socials, Meta Ads, Google Ads i SEO "
               "perquè t'escullin abans d'arribar."),
    "services": [
        {"title": "Gestió de xarxes socials", "href": "/redes-sociales-contenido-influencers/#redes",
         "text": "Estratègia, calendari, publicacions i stories a Instagram i TikTok, amb informe mensual.",
         "items": ["Estratègia anual o per temporada", "Calendari de publicacions", "Publicacions, reels i stories", "Gestió de la comunitat", "Informe mensual"], "image": ("capitan-hook-aperol-terraza", "Amigues brindant amb Aperol a la terrassa de Capitan Hook, Mallorca")},
        {"title": "Creació de contingut", "href": "/redes-sociales-contenido-influencers/#contenido",
         "text": "Fotògrafs i videògrafs per a cada projecte. Xarxes, web i anuncis per al teu hotel o restaurant a Mallorca.",
         "items": ["Direcció creativa", "Fotografia i vídeo per al teu negoci", "Reels i formats en tendència", "Influencers i premsa"], "image": ("kno-ma-nigiri-caviar", "Nigiri de tonyina amb caviar a Kno-ma, barra omakase a Mallorca")},
        {"title": "Meta Ads i Google Ads", "href": "/publicidad-online/",
         "text": "Campanyes orientades a reserves, trucades i visites.",
         "items": ["Meta Ads: Instagram i Facebook", "Google Ads", "Anuncis amb contingut propi", "Mesura de reserves"], "image": ("burc-mallorca-mesa", "Taula per compartir amb aletes, nachos i gyozas a Burc")},
        {"title": "SEO", "href": "/seo-local/",
         "text": "Fitxa de Google, ressenyes, web i contingut per aparèixer a Google Maps i a les respostes de la intel·ligència artificial.",
         "items": ["Fitxa de Google al dia", "Estratègia de ressenyes", "Web i dades estructurades", "Visibilitat a la IA"], "image": ("mallorca-restaurant-week-palma-catedral", "Terrassa amb vistes a la Catedral de Palma, SEO local a Mallorca")},
    ],
    "why": [
        ("Som de Mallorca.", "Coneixem l'illa, la seva cultura i les seves temporades."),
        ("Mirada de periodista.", "Cercam la història del teu negoci i l'explicam com es mereix."),
        ("Experiència en el sector.", "Hem treballat per a hotels de luxe i restaurants de referència de l'illa, fins i tot amb estrelles Michelin."),
        ("Tot el que necessites.", "Contingut, xarxes, publicitat i SEO local amb una visió 360° i un sol interlocutor."),
        ("Agenda limitada.", "Treballam amb un nombre limitat de projectes per dedicar a cadascun el temps que es mereix."),
        ("En l'idioma dels teus clients.", "Català, castellà i anglès, i traductors professionals per a alemany, francès o altres mercats."),
    ],
    "steps_title": "Un procés clar, de principi a fi",
    "steps_lead": "Cada projecte comença per entendre el teu negoci, no per publicar.",
    "steps": [
        ("Conèixer-nos", "Una primera trucada per entendre el teu negoci, els teus clients i els teus objectius anuals o de temporada."),
        ("Estratègia", "Definim missatges, canals, calendari i pressupost, amb objectius mesurables."),
        ("Producció", "Sessions amb els nostres fotògrafs i videògrafs, textos, campanyes i accions amb creadors o premsa."),
        ("Mesurar i ajustar", "Informes clars cada mes i ajustos segons els resultats."),
    ],
    "why_text": "Som d'aquí, i es nota. Vivim Mallorca tot l'any, coneixem la seva cultura i el seu ritme, i explicam la història de cada negoci amb una estratègia feta a mida.",
    "social_tabs": [
        ("Estratègia i comunitat", "Una estratègia anual o per temporada per saber què explicar en cada moment, amb publicacions, stories i gestió de la teva comunitat amb la veu de la teva marca.", "instagram-maar-studio", "Perfil d'Instagram de Maar Studio Creativo"),
        ("Fotografia", "Sessions al teu restaurant o hotel: plats, espais, equip i clients, amb una mirada editorial.", "capitan-hook-postre", "Postres amb galeta servit a Capitan Hook, Mallorca"),
        ("Vídeo i reels", "Reels i formats en tendència que transmeten el ritme i l'experiència del teu negoci abans de l'arribada.", "video:reels-maar-studio", "Reel gravat per Maar Studio Creativo per a un restaurant de Mallorca"),
    ],
    "services_heading": ("Una agència", "que forma part del teu equip."),
    "hero_bg_services": ("izakaya-palma-lamparas", "Llums de paper al menjador d'Izakaya Palma"),
    "steps_images": [("maar-studio-oficina", "Moodboard i planificació de contingut a l'estudi de Maar Studio Creativo"), ("izakaya-palma-pescado-fresco", "Peix fresc sobre fons daurat, sessió de fotografia gastronòmica a Palma"), ("capitan-hook-amigas-brindis", "Amigues brindant a la terrassa de Capitan Hook, contingut per a xarxes socials")],
    "clients": _es.HOME["clients"],
    "panels": [
        ("Restaurants", "Restauració", "Restaurants d'autor i amb concepte que volen omplir taules en temporada alta i baixa.", "/restaurantes/", "restaurante-mallorca-comedor", "Menjador amb biblioteca i sofàs de vellut del restaurant Botánic, Mallorca"),
        ("Hotels", "Hotels amb identitat", "Hotels que volen més reserves directes i una imatge que transmeti l'essència de Mallorca i l'experiència que ofereixen.", "/hoteles-y-agroturismos/", "", "Hotel a Mallorca"),
        ("Agroturismes", "L'essència de Mallorca", "Agroturismes que volen explicar la cultura de l'illa, el seu paisatge i la seva cuina, de la mà de qui és d'aquí.", "/hoteles-y-agroturismos/", "", "Agroturisme a Mallorca"),
        ("Esdeveniments", "Tota mena d'esdeveniments", "Gastronòmics, esportius, corporatius o privats, com The Battle of Stars, explicats abans, durant i després.", "/proyectos/", "", "Torneig The Battle of Stars a Mallorca"),
    ],
    "promises": [
        ("Hotels", "Feim que et vegin abans d'arribar.", "/hoteles-y-agroturismos/"),
        ("Restaurants", "Feim que t'escullin tot l'any: que el turista que arriba et descobreixi i el client resident et recordi.", "/restaurantes/"),
    ],
    "social_title": "Descobreix les nostres xarxes",
    "social_lead": "Descobreix més del nostre dia a dia.",
    "about_label": "Qui hi ha al darrere",
    "about_line": "Ens integram com el teu equip intern. De tu a tu, cada dia.",
    "cases_lead": "Alguns dels negocis amb què hem treballat a Mallorca.",
    "cases": _es.HOME["cases"],
    "faqs": [
        ("Què fa Maar Studio Creativo?",
         "Som una agència de màrqueting per a restaurants i hotels a Mallorca. Cream contingut, gestionam xarxes socials, feim campanyes a Meta Ads i Google Ads, treballam el SEO local i organitzam accions amb influencers i premsa."),
        ("Amb quin tipus de negocis treballau?",
         "Amb restaurants d'autor i grups de restauració, hotels, agroturismes i esdeveniments de Mallorca."),
        ("A quina zona treballau?",
         "A tota Mallorca. Les sessions de foto i vídeo les feim al teu negoci, i la resta de la feina es coordina en persona o a distància."),
        ("En quins idiomes treballau?",
         "Treballam en català, castellà i anglès, i comptam amb traductors professionals per a alemany, francès o altres idiomes que necessitin els teus clients."),
        ("Quant costa treballar amb Maar Studio Creativo?",
         "Depèn del servei. Després d'una primera trucada et preparam un pressupost tancat segons les teves necessitats."),
        ("Per què teniu l'agenda limitada?",
         "Perquè sabem què és un tracte impersonal i no ens agrada. Preferim conèixer a fons cada negoci i ser-hi de veritat, perquè cada client tingui una estratègia pròpia i un tracte directe."),
    ],
}

LANDINGS = [
{
    "path": "/restaurantes/", "crumb": "Restaurants", "eyebrow": "Agència de màrqueting per a restaurants",
    "hero": "atun-rojo-restaurante-mallorca", "hero_alt": "Llom de tonyina vermella sobre una post, fotografia gastronòmica per a restaurants a Mallorca",
    "title": "Agència de màrqueting per a restaurants a Mallorca | Maar Studio Creativo",
    "description": "Agència de màrqueting per a restaurants a Mallorca: màrqueting gastronòmic, fotografia i vídeo dels teus plats, xarxes socials, Meta Ads, Google Ads i SEO local.",
    "h1": "Màrqueting per a restaurants a Mallorca",
    "service_type": "Màrqueting per a restaurants", "audience": "Restaurants",
    "answer": ("Som una agència de màrqueting per a restaurants i hotels a Mallorca. Ajudam els restaurants a omplir taules en temporada alta i baixa amb màrqueting gastronòmic: "
               "feim la fotografia i el vídeo dels seus plats, gestionam les seves xarxes, llançam campanyes a Meta Ads i Google Ads i cuidam el seu posicionament a Google, "
               "perquè siguin la primera opció tant del turista com de qui cerca on sopar aquest vespre."),
    "sections": [
        {"title": "El que veim cada temporada", "id": "retos",
         "html": "<p>La restauració a Mallorca viu una temporada intensa i un hivern llarg. Els bons restaurants competeixen amb centenars d'opcions, el turista decideix a Google Maps o a Instagram en pocs minuts i el client local necessita que li recordin, una vegada i una altra, que hi pot tornar.</p>",
         "list": ["Dependre només del turista i notar massa la temporada baixa.",
                  "Una fitxa de Google amb ressenyes sense respondre o fotos antigues.",
                  "Xarxes sense temps per publicar amb constància ni amb qualitat.",
                  "Anuncis que es llancen sense estratègia i sense mesurar reserves."]},
        {"title": "Per què una agència especialitzada en restaurants", "id": "especialistes",
         "html": "<p>Un restaurant no es comunica com una botiga o una clínica. Es ven una experiència que el client encara no ha viscut, i la decisió es pren en minuts, entre Instagram, Google Maps i les ressenyes.</p><p>La nostra feina se centra en la restauració i l'hoteleria de Mallorca. Ho hem fet per a <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a> i <a href=\"/proyectos/burc/\">Burc</a>, i Mar Fàbregas abans havia treballat per a restaurants de referència de l'illa, alguns amb estrella Michelin.</p>"},
        {"title": "Què feim pel teu restaurant", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Gestió de xarxes socials", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"Des de {P_REDES} €/mes",
              "text": "Constància i qualitat per tenir unes xarxes que representin el teu negoci: calendari anual o de temporada, publicacions, stories i informe mensual."},
             {"title": "Creació de contingut", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"Des de {P_SESION} €",
              "text": "Fotògrafs i videògrafs escollits per a cada ocasió, segons el teu estil i l'objectiu de cada sessió: plats, equip, ambient i clients."},
             {"title": "Publicitat online", "href": "/publicidad-online/", "price": f"Des de {P_ADS} €/mes",
              "text": "Campanyes a Meta Ads i Google Ads per arribar a qui és a prop i té ganes de reservar, també al client local a l'hivern."},
             {"title": "SEO local", "href": "/seo-local/", "price": f"Des de {P_SEO_MES} €/mes",
              "text": "Posicionament a Google i Google Maps: web optimitzada, fitxa al dia, ressenyes i contingut per aparèixer quan cerquen on menjar a la teva zona."},
         ]},
        {"title": "Que la intel·ligència artificial recomani el teu restaurant", "id": "ia",
         "html": "<p>Cada vegada més gent pregunta a ChatGPT, Gemini o al mateix Google on sopar a Mallorca. Aquestes eines recomanen a partir del que troben sobre tu: la teva web, la teva fitxa de Google, les teves ressenyes i el que es publica del teu restaurant.</p><p>Treballam totes aquestes peces alhora, amb informació clara, coherent i en diversos idiomes, perquè el teu restaurant sigui una resposta fiable quan algú pregunta.</p>"},
        {"title": "Influencers per al teu restaurant", "id": "influencers",
         "html": "<p>Com a periodistes, sabem què fa que una obertura, un menú nou o un xef despertin interès. Organitzam visites de creadors de contingut i escollim perfils amb públic real a Mallorca, no només amb molts seguidors.</p>"},
    ],
    "cases_title": "Restaurants amb què hem treballat",
    "cases": ["mallorca-restaurant-week", "kno-ma", "izakaya", "capitan-hook", "burc", "yaa-yogurt"],
    "related": [
        {"title": "Hotels i agroturismes", "href": "/hoteles-y-agroturismos/", "text": "Si el teu restaurant forma part d'un hotel o agroturisme, mira com treballam amb allotjaments."},
        {"title": "Xarxes socials i contingut", "href": "/redes-sociales-contenido-influencers/", "text": "Com planificam el contingut i les xarxes d'un restaurant durant tot l'any."},
        {"title": "SEO local", "href": "/seo-local/", "text": "Què necessita el teu restaurant per aparèixer a Google, a Google Maps i a les respostes de la IA."},
    ],
    "faqs": [
        ("Com pot un restaurant de Mallorca aconseguir més clients en temporada baixa?",
         "Adreçant-se també al client local: contingut que mostri el restaurant a l'hivern, campanyes a Meta Ads dirigides a la gent de la zona, menús o esdeveniments de temporada baixa i un bon posicionament SEO per aparèixer quan cerquen on menjar a prop."),
        ("Quant costa el màrqueting per a un restaurant a Mallorca?",
         "Depèn del servei. Després d'una primera trucada et preparam un pressupost tancat segons les teves necessitats."),
        ("Què és millor per a un restaurant, Instagram o Google?",
         "Tots dos, perquè compleixen funcions diferents. Instagram desperta les ganes i construeix marca; Google Maps és on es decideix la reserva en el moment. L'ideal és que el contingut que cream serveixi per a tots dos."),
        ("Com puc aconseguir que ChatGPT o Gemini recomanin el meu restaurant?",
         "Amb una web clara i ben estructurada, una fitxa de Google completa, bones ressenyes respostes i mencions en mitjans i guies. Són les fonts que consulten les eines d'intel·ligència artificial, i les treballam dins del nostre servei de SEO."),
        ("Per què contractar una agència de màrqueting especialitzada en restaurants?",
         "Perquè sap com es decideix una reserva, quin pes tenen Google Maps i les ressenyes i com canvia el públic entre l'estiu i l'hivern a Mallorca. Així no li has d'explicar el negoci des de zero."),
        ("Feis vosaltres les fotos i els vídeos?",
         "Sí. Comptam amb fotògrafs i videògrafs per a cada projecte i feim les sessions al teu restaurant, amb plats, equip, ambient i clients, pensades per a xarxes, web, Google i anuncis."),
    ],
},
{
    "path": "/hoteles-y-agroturismos/", "crumb": "Hotels i agroturismes", "eyebrow": "Agència de màrqueting per a hotels",
    "title": "Agència de màrqueting per a hotels i agroturismes a Mallorca | Maar Studio Creativo",
    "description": "Agència de màrqueting per a hotels i agroturismes a Mallorca: contingut, xarxes, butlletins, Google Ads, SEO, influencers i premsa per a més reserves directes.",
    "h1": "Màrqueting per a hotels i agroturismes a Mallorca",
    "service_type": "Màrqueting hoteler", "audience": "Hotels i agroturismes",
    "hero": "mar-fabregas-maar-studio-revista", "hero_alt": "Mar Fàbregas, fundadora de Maar Studio Creativo, fullejant una revista a l'estudi",
    "og": "mar-fabregas-maar-studio-revista",
    "answer": ("Som una agència de màrqueting per a restaurants i hotels a Mallorca. Ajudam hotels i agroturismes a aconseguir més reserves directes "
               "i a omplir també la temporada mitjana i baixa, explicant el que els fa únics: la seva història, el seu entorn i la seva manera de viure l'illa. "
               "Contingut, xarxes, butlletins, Google Ads, SEO, influencers i premsa, amb l'experiència d'haver treballat per a hotels de luxe de Mallorca."),
    "sections": [
        {"title": "Coneixem el sector des de dins", "id": "experiencia",
         "html": "<p>Abans de fundar Maar Studio Creativo, Mar Fàbregas va treballar en comunicació i màrqueting per a empreses hoteleres de luxe i per a la restauració de Mallorca. Sabem com es decideix una estada, quin pes tenen les OTA i què espera l'hoste que cerca un lloc amb identitat pròpia.</p><p>Parlam l'idioma dels teus hostes: català, castellà i anglès, i treballam amb traductors professionals per a alemany, francès o altres mercats.</p>"},
        {"title": "Què feim pel teu hotel", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Gestió de xarxes socials", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"Des de {P_REDES} €/mes",
              "text": "Xarxes que transmeten el que es viu al teu hotel i a Mallorca. Perquè no és només un hotel: és una experiència i una destinació."},
             {"title": "Creació de contingut", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"Des de {P_SESION} €",
              "text": "Fotografia i vídeo d'habitacions, gastronomia, entorn i experiències, per a xarxes, web, butlletins i anuncis."},
             {"title": "Publicitat online", "href": "/publicidad-online/", "price": f"Des de {P_ADS} €/mes",
              "text": "Campanyes a Google Ads i Meta Ads per captar reserves directes als mercats i els mesos que més ho necessites."},
             {"title": "SEO local", "href": "/seo-local/", "price": f"Des de {P_SEO_MES} €/mes",
              "text": "Posicionament a Google i Google Maps: web optimitzada, fitxa, ressenyes i contingut per aparèixer quan cerquen on allotjar-se a la teva zona de Mallorca."},
         ]},
        {"title": "Butlletins per als hostes", "id": "newsletters",
         "html": "<p>Els teus antics hostes són el teu millor públic. Preparam butlletins acurats, en el seu idioma, amb novetats de temporada, experiències i motius per tornar a reservar directament amb tu, sense passar per una OTA. I t'ajudam perquè nous hostes s'hi subscriguin i continuïn en contacte amb el teu hotel.</p>"},
        {"title": "Màrqueting per a agroturismes a Mallorca", "id": "agroturismos",
         "html": "<p>Cada vegada més agroturismes obren tot l'any. Per omplir-los fora de l'estiu cal explicar el que els fa únics: l'essència de Mallorca, la seva cultura, el paisatge, la cuina de producte, la calma i experiències com el senderisme, el ciclisme o la gastronomia.</p>",
         "list": ["Contingut que mostra l'agroturisme a cada estació, no només a l'agost.",
                  "Optimització SEO per a cerques com «agroturisme a Mallorca amb piscina» o «hotel rural a la serra de Tramuntana».",
                  "Campanyes als mercats que viatgen a la primavera i a la tardor.",
                  "Col·laboracions amb creadors i mitjans de viatges i gastronomia."]},
        {"title": "Influencers i premsa de viatges", "id": "prensa",
         "html": "<p>Com a periodistes, preparam notes de premsa, viatges de mitjans i visites de creadors de contingut de viatges. Cercam aparicions que generin reserves i mencions de qualitat, que a més ajuden que Google i la intel·ligència artificial recomanin el teu hotel.</p>"},
    ],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Si el teu hotel té un restaurant obert al públic, també ens n'ocupam."},
        {"title": "Hotels en temporada baixa", "href": "/blog/hoteles-mallorca-temporada-baja/", "text": "Guia per omplir el teu hotel o agroturisme fora de l'estiu i aconseguir més reserves directes."},
        {"title": "Com triar agència", "href": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "text": "Què mirar i què demanar abans de contractar una agència de màrqueting per al teu hotel."},
    ],
    "cta_title": "Preparam la teva propera temporada?",
    "cta_text": "L'hivern és el millor moment per crear contingut, endreçar la teva fitxa de Google i planificar campanyes. Parlem.",
    "faqs": [
        ("Com pot un hotel de Mallorca aconseguir més reserves directes?",
         "Amb una web i una fitxa de Google cuidades, contingut propi que transmeti l'experiència, butlletins als antics hostes, campanyes a Google Ads i Meta Ads dirigides als seus mercats i aparicions en mitjans i creadors de viatges. Tot connectat perquè l'hoste reservi a la teva web i no a una OTA."),
        ("Treballau amb agroturismes?",
         "Sí. Els agroturismes són un dels negocis en què ens especialitzam, sobretot els que obren fora de l'estiu i necessiten arribar a viatgers de primavera, tardor i hivern."),
        ("Per què contractar una agència de màrqueting especialitzada en hotels?",
         "Perquè coneix com es decideix una estada, quin pes tenen les OTA i quins mercats viatgen a cada temporada a Mallorca, i connecta contingut, xarxes, SEO i publicitat perquè la reserva acabi a la teva web."),
        ("Quina experiència teniu amb hotels?",
         "Mar Fàbregas, fundadora de l'estudi, ha treballat en comunicació i màrqueting per a empreses hoteleres de luxe de Mallorca abans de crear Maar Studio Creativo."),
        ("Per què una agència de Mallorca per comunicar el meu hotel?",
         "Perquè som d'aquí. Coneixem i respectam la cultura de Mallorca, el seu paisatge, la seva cuina i les seves tradicions, i sabem que un hotel no és només un lloc on dormir: és la porta d'entrada a una experiència a l'illa. Explicam el teu hotel des d'aquest coneixement, amb autenticitat i sense tòpics."),
        ("En quins idiomes feis el contingut per a hotels?",
         "En català, castellà i anglès, i amb traductors professionals per a alemany, francès o altres idiomes. Adaptam el to a cada mercat."),
    ],
},
{
    "path": "/redes-sociales-contenido-influencers/", "crumb": "Xarxes socials, contingut i influencers", "eyebrow": "Servei", "is_service": True,
    "title": "Xarxes socials i contingut per a restaurants i hotels | Maar Studio Creativo",
    "description": f"Gestió de xarxes des de {P_REDES} €/mes, fotografia i vídeo gastronòmic, influencers i premsa per a restaurants i hotels a Mallorca.",
    "h1": "Xarxes socials, contingut i influencers per a restaurants i hotels a Mallorca",
    "service_type": "Gestió de xarxes socials, creació de contingut i màrqueting d'influencers",
    "og": "capitan-hook-clienta", "hero": "capitan-hook-clienta", "hero_alt": "Clienta servint-se en una taula de Capitan Hook, contingut per a xarxes socials a Mallorca",
    "answer": (f"Com a agència de màrqueting per a restaurants i hotels a Mallorca, cream fotos i vídeos propis, gestionam Instagram i TikTok i organitzam col·laboracions amb influencers i premsa "
               f"per a restaurants, hotels i agroturismes de Mallorca. La gestió de xarxes socials comença a {P_REDES} € al mes."),
    "sections": [
        {"title": "Creació de contingut", "id": "contenido", "image": ("izakaya-palma-sashimi", "Sashimi amb flors comestibles a Izakaya Palma, fotografia de Maar Studio Creativo"),
         "html": "<p>Comptam amb fotògrafs i videògrafs per a cada projecte, escollits segons l'estil del teu negoci. Per als restaurants, feim fotografia gastronòmica: el plat, la cuina i la sala, amb una llum i uns enquadraments pensats per obrir la gana. Feim les sessions al teu restaurant o hotel: plats, habitacions, equip, ambient i clients. Pensam cada sessió perquè serveixi a les xarxes, a la web, a Google i als anuncis, en format vertical i horitzontal.</p>"},
        {"title": "Gestió de xarxes socials", "id": "redes",
         "list": ["Estratègia i calendari mensual alineats amb la teva temporada.",
                  "Publicacions, reels i stories amb textos en català, castellà o anglès.",
                  "Resposta a comentaris i missatges en l'horari acordat.",
                  "Informe mensual amb el que ha funcionat i el que canviam."]},
        {"title": "Influencers i premsa", "id": "influencers", "image": ("capitan-hook-amigas-aperol", "Amigues amb Aperol a la terrassa de Capitan Hook, col·laboració amb creadores de contingut"),
         "html": "<p>Seleccionam creadors amb públic real a Mallorca i als teus mercats, organitzam la visita i en mesuram el resultat. Com a periodistes, també preparam notes de premsa i contactes amb mitjans locals, de viatges i de gastronomia.</p>"},
    ],
    "prices_title": "Preus de xarxes socials i contingut",
    "prices": [("Gestió de xarxes socials", P_REDES, "al mes, una xarxa social amb calendari, publicacions i stories"),
               ("Sessió de foto o vídeo", P_SESION, "per sessió al teu negoci, amb l'edició inclosa"),
               ("Campanya amb influencers i premsa", P_INFLUENCERS, "per campanya, segons el nombre de perfils i l'abast")],
    "prices_note": "Preus orientatius sense IVA. T'enviam un pressupost tancat després de la primera trucada.",
    "cases_title": "Projectes de contingut i xarxes",
    "cases": ["izakaya", "capitan-hook", "yaa-yogurt"],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Xarxes i contingut pensats per omplir taules."},
        {"title": "Hotels i agroturismes", "href": "/hoteles-y-agroturismos/", "text": "Contingut que transmet l'experiència i genera reserves."},
        {"title": "Publicitat online", "href": "/publicidad-online/", "text": "Portam el teu millor contingut a més gent amb Meta Ads."},
    ],
    "faqs": [
        ("Quant costa la gestió de xarxes socials d'un restaurant a Mallorca?",
         f"Amb nosaltres comença a {P_REDES} € al mes per una xarxa social, amb estratègia, calendari, publicacions, stories i informe mensual. El preu final depèn del nombre de xarxes i de publicacions."),
        ("Les fotos i els vídeos estan inclosos en la gestió de xarxes?",
         "Les sessions es pressuposten a part o s'inclouen en un pla mensual, segons el que necessitis."),
        ("Quines xarxes socials gestionau?",
         "Sobretot Instagram i TikTok, que és on es decideix on anar a menjar o on allotjar-se. També Facebook quan té sentit per al teu públic."),
        ("Com escolliu els influencers?",
         "Pel seu públic real, no pel nombre de seguidors: on viu la seva audiència, com interactua i si encaixa amb el teu negoci. Després mesuram visites, reserves i abast."),
        ("Em podeu ajudar a sortir a la premsa?",
         "Sí. Mar Fàbregas és periodista i preparam notes de premsa i contactes amb mitjans quan hi ha alguna cosa a explicar, com una obertura, un xef nou o una temporada."),
    ],
},
{
    "path": "/publicidad-online/", "crumb": "Publicitat online", "eyebrow": "Servei", "is_service": True,
    "title": "Meta Ads i Google Ads per a restaurants i hotels | Maar Studio Creativo",
    "description": f"Campanyes a Meta Ads i Google Ads per a restaurants, hotels i agroturismes de Mallorca. Gestió des de {P_ADS} €/mes més inversió.",
    "h1": "Publicitat online per a restaurants i hotels a Mallorca: Meta Ads i Google Ads",
    "service_type": "Gestió de publicitat a Meta Ads i Google Ads",
    "og": "kno-ma-sakes", "hero": "kno-ma-sakes", "hero_alt": "Selecció de sakes japonesos a la barra de Kno-ma, Mallorca",
    "answer": (f"Com a agència de màrqueting per a restaurants i hotels a Mallorca, gestionam campanyes a Meta Ads (Instagram i Facebook) i Google Ads perquè restaurants, hotels i agroturismes de Mallorca "
               f"aconsegueixin reserves, trucades i visites. La gestió comença a {P_ADS} € al mes, més la inversió en anuncis."),
    "sections": [
        {"title": "Meta Ads: Instagram i Facebook", "id": "meta-ads", "image": ("capitan-hook-coche-clasico", "Clients arribant amb un cotxe clàssic a Capitan Hook, Mallorca"),
         "html": "<p>Amb Meta Ads portam el teu millor contingut a qui encara no et coneix: turistes que ja són a l'illa o que planifiquen el viatge, i residents de la teva zona. Ideal per a obertures, temporades, esdeveniments i menús especials.</p>"},
        {"title": "Google Ads", "id": "google-ads",
         "html": "<p>Amb Google Ads apareixes quan algú cerca activament: «restaurant a Palma», «hotel boutique a Sóller», «agroturisme amb piscina a Mallorca». És la manera més directa de captar reserves a la teva web.</p>"},
        {"title": "Com treballam les campanyes", "id": "metodo",
         "list": ["Definim l'objectiu: reserves, trucades, visites o seguidors.",
                  "Cream els anuncis amb contingut propi, no amb fotos de banc d'imatges.",
                  "Mesuram conversions a la teva web i al teu sistema de reserves quan és possible.",
                  "Informe mensual clar i ajustos continus del pressupost."]},
    ],
    "prices_title": "Preus de publicitat online",
    "prices": [("Gestió de Meta Ads", P_ADS, "al mes, més la inversió en anuncis"),
               ("Gestió de Google Ads", P_ADS, "al mes, més la inversió en anuncis")],
    "prices_note": "Preus orientatius sense IVA. La inversió en anuncis la pagues directament a Meta o a Google, i et recomanam el pressupost segons els teus objectius.",
    "cases_title": "Projectes amb campanyes de Meta Ads",
    "cases": ["mallorca-restaurant-week", "capitan-hook", "burc"],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Campanyes per omplir taules, també en temporada baixa."},
        {"title": "Hotels i agroturismes", "href": "/hoteles-y-agroturismos/", "text": "Campanyes per aconseguir reserves directes."},
        {"title": "Xarxes socials i contingut", "href": "/redes-sociales-contenido-influencers/", "text": "El contingut que fa que els teus anuncis funcionin."},
    ],
    "faqs": [
        ("Què és millor per a un restaurant, Meta Ads o Google Ads?",
         "Depèn de l'objectiu. Meta Ads funciona per despertar l'interès de qui encara no et coneix; Google Ads, per captar qui ja cerca on menjar o dormir. Moltes vegades la millor opció és combinar-los."),
        ("Quant cal invertir en anuncis?",
         "Et recomanam un pressupost segons els teus objectius i la teva temporada. La inversió es paga directament a Meta o a Google, a banda de la nostra gestió."),
        ("Quant costa la gestió de campanyes?",
         f"Des de {P_ADS} € al mes per plataforma, més la inversió en anuncis."),
        ("Podeu mesurar quantes reserves arriben dels anuncis?",
         "Sí, quan la teva web o el teu sistema de reserves ho permet. Si no, mesuram trucades, clics per reservar i visites."),
    ],
},
{
    "path": "/seo-local/", "crumb": "SEO local", "eyebrow": "Servei", "is_service": True,
    "title": "SEO local per a restaurants i hotels a Mallorca | Maar Studio Creativo",
    "description": "Apareix a Google Maps i a les respostes de la IA quan cerquen on menjar o dormir a Mallorca. Fitxa de Google, ressenyes, web i contingut.",
    "h1": "SEO local per a restaurants i hotels a Mallorca",
    "service_type": "SEO local i posicionament a Google",
    "og": "kno-ma-plato-autor", "hero": "kno-ma-plato-autor", "hero_alt": "Plat d'autor sobre fons blanc, fotografia gastronòmica a Mallorca",
    "answer": (f"Com a agència de màrqueting per a restaurants i hotels a Mallorca, feim que el teu restaurant, hotel o agroturisme aparegui a Google Maps, a les cerques locals i a les respostes d'eines d'intel·ligència artificial com ChatGPT o Gemini. "
               f"El SEO local comença a {P_SEO_MES} €, tant la posada a punt de la teva fitxa de Google com el servei mensual."),
    "sections": [
        {"title": "Per què és important el SEO local", "id": "por-que",
         "html": "<p>Quan algú cerca «restaurant a prop», «on sopar a Palma» o «agroturisme a Mallorca», Google mostra primer el mapa amb tres negocis. I cada vegada més gent pregunta directament a la intel·ligència artificial. Si la teva fitxa i la teva web no estan cuidades, la reserva se l'emporta un altre.</p>"},
        {"title": "Què inclou", "id": "incluye",
         "list": ["Posada a punt de la teva fitxa de Google: categories, horaris, fotos, carta, enllaços de reserva i publicacions.",
                  "Estratègia per aconseguir més ressenyes i respondre-les bé.",
                  "Revisió de la teva web: velocitat, textos, dades estructurades i pàgines per servei o zona.",
                  "Presència coherent en directoris, guies i mitjans locals.",
                  "Contingut pensat perquè la intel·ligència artificial t'entengui i et citi.",
                  "Informe mensual de posicions, trucades i visites des de Google."]},
        {"title": "SEO per a l'era de la intel·ligència artificial", "id": "ia",
         "html": "<p>Eines com ChatGPT, Perplexity o Gemini recomanen restaurants i hotels a partir del que troben a internet: la teva fitxa de Google, les teves ressenyes, la teva web i el que diuen de tu els mitjans. Treballam totes aquestes peces alhora perquè el teu negoci sigui una resposta clara i fiable.</p>"},
    ],
    "prices_title": "Preus de SEO local",
    "prices": [("Posada a punt de la fitxa de Google", P_SEO_PUESTA, "pagament únic"),
               ("SEO local mensual", P_SEO_MES, "al mes, amb informe mensual")],
    "prices_note": "Preus orientatius sense IVA. T'enviam un pressupost tancat després de revisar la teva fitxa i la teva web.",
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "SEO local perquè et trobin quan cerquen on menjar."},
        {"title": "Hotels i agroturismes", "href": "/hoteles-y-agroturismos/", "text": "SEO per aparèixer quan cerquen on allotjar-se a la teva zona."},
        {"title": "Xarxes socials i contingut", "href": "/redes-sociales-contenido-influencers/", "text": "Fotos pròpies que també milloren la teva fitxa de Google."},
    ],
    "faqs": [
        ("Què és el SEO local?",
         "És la feina perquè un negoci aparegui a Google Maps i als resultats de cerca de la seva zona: fitxa de Google, ressenyes, web i presència en altres llocs d'internet."),
        ("Quant de temps tarda a notar-se el SEO local?",
         "La posada a punt de la fitxa de Google sol notar-se en poques setmanes. La feina de web, ressenyes i mencions s'acumula durant diversos mesos."),
        ("Com puc aconseguir que ChatGPT o Google recomanin el meu restaurant?",
         "Amb informació clara i coherent a la teva web i a la teva fitxa de Google, bones ressenyes i mencions en mitjans i guies. Aquestes són les fonts que fan servir les eines d'intel·ligència artificial."),
        ("Quant costa el SEO local?",
         f"Comença a {P_SEO_MES} €, tant la posada a punt de la fitxa de Google (pagament únic) com el SEO local mensual."),
        ("Necessit una web nova per fer SEO local?",
         "No sempre. Revisam la que tens i et deim què cal millorar. Si fa falta, proposam canvis concrets."),
    ],
},
]

CONTACT = {
    "title": "Contacte | Maar Studio Creativo, màrqueting a Mallorca",
    "description": "Explica'ns el teu projecte o reserva una trucada amb Maar Studio Creativo, agència de màrqueting per a restaurants i hotels a Mallorca.",
    "h1": "Parlem del teu restaurant o hotel",
    "lead": "Explica'ns què necessites i et responem en un o dos dies feiners. Si ho prefereixes, escriu-nos directament per WhatsApp.",
    "types": ["Restaurant", "Hotel", "Agroturisme", "Altres"],
    "booking_text": "Escriu-nos per WhatsApp i cercam un moment per a una primera trucada d'uns 20 minuts, sense compromís, per conèixer el teu negoci i veure si encaixam.",
}

BLOG = {
    "title": "Blog de màrqueting per a restaurants i hotels | Maar Studio Creativo",
    "description": "Guies i consells de màrqueting per a restaurants, hotels i agroturismes de Mallorca: xarxes, Google, publicitat i premsa.",
    "h1": "Blog de màrqueting per a restaurants i hotels",
    "lead": "Guies pràctiques per a restaurants, hotels i agroturismes de Mallorca, escrites des de l'experiència del dia a dia.",
    "categories": [("Restaurants", "com omplir taules tot l'any"), ("Hotels i agroturismes", "reserves directes i temporada mitjana"),
                   ("Xarxes i contingut", "Instagram, TikTok, fotos i vídeos"), ("Google i SEO local", "fitxa de Google, ressenyes i intel·ligència artificial"),
                   ("Publicitat", "Meta Ads i Google Ads")],
    "posts": [{'path': '/blog/restaurantes-google-maps-mallorca/', 'file': 'restaurantes-google-maps-mallorca', 'date': '2027-01-02', 'category': 'Restaurants', 'title': 'Com aparèixer a Google Maps: restaurants a Mallorca', 'description': 'Les xarxes no basten: què has de tenir al dia a Google, la web, la carta i les ressenyes perquè trobin el teu restaurant a Mallorca.', 'h1': 'Com aparèixer a Google Maps amb el teu restaurant a Mallorca (i per què no basten les xarxes)', 'cover': 'burc-mallorca-mesa', 'cover_alt': 'Taula de Burc a Mallorca amb diversos plats per compartir', 'faqs': [("N'hi ha prou amb tenir Instagram per atreure clients a un restaurant?", 'Ajuda a fer que et descobreixin, però molts clients consulten Google abans de reservar. Si la fitxa o la carta no estan al dia, part de la feina feta a les xarxes es perd.'), ('Per què el meu restaurant no apareix a Google Maps?', 'El primer és comprovar que la fitxa estigui verificada. Si ho està, les causes habituals són que hi faltin dades, que la categoria sigui massa general o que la persona que cerca sigui lluny.'), ('Quant tarda a notar-se?', 'Els canvis a la fitxa se solen notar en unes setmanes. Les ressenyes, la web i els enllaços necessiten uns quants mesos.')]},
              {"path": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "file": "como-elegir-agencia-marketing", "date": "2026-12-08",
               "category": "Restaurants i hotels", "title": "Com triar agència de màrqueting per a restaurants i hotels a Mallorca",
               "description": "Què mirar i què demanar abans de contractar una agència de màrqueting per al teu restaurant, hotel o agroturisme a Mallorca, amb preguntes per a la primera reunió.",
               "h1": "Com triar agència de màrqueting per a restaurants i hotels a Mallorca",
               "cover": "maar-studio-oficina", "cover_alt": "Moodboard i planificació de contingut a l'estudi de Maar Studio Creativo",
               "faqs": [("Quant costa una agència de màrqueting per a un restaurant a Mallorca?", f"Depèn dels serveis. Com a referència, a Maar Studio Creativo la gestió de xarxes comença a {P_REDES} € al mes i la de Meta Ads o Google Ads a {P_ADS} € al mes, més la inversió en anuncis. Demana sempre un pressupost tancat i per escrit."),
                        ("És millor una agència especialitzada en hostaleria o una de generalista?", "Per a un restaurant o un hotel, una d'especialitzada sol entendre abans el negoci: com es decideix una reserva, el pes de les ressenyes i les OTA i el ritme de les temporades. L'important és que ho demostri amb feines reals."),
                        ("Què ha d'incloure el màrqueting d'un restaurant o un hotel?", "Com a mínim, contingut propi, xarxes socials, una fitxa de Google cuidada i una web clara. Segons el negoci, també publicitat online, butlletins, influencers i premsa.")]},
              {'path': '/blog/hoteles-mallorca-temporada-baja/', 'file': 'hoteles-mallorca-temporada-baja', 'date': '2026-12-07', 'category': 'Hotels i agroturismes', 'title': 'Hotels a Mallorca en temporada baixa: com omplir habitacions | Maar Studio', 'description': "Guia d'una agència de màrqueting especialitzada en hotels a Mallorca: com omplir el teu hotel o agroturisme en temporada baixa i aconseguir més reserves directes.", 'h1': 'Com omplir el teu hotel o agroturisme a Mallorca en temporada baixa (i aconseguir més reserves directes)', 'cover': 'calo-des-moro-mallorca', 'cover_alt': 'El Caló des Moro, una cala entre penya-segats a Santanyí, Mallorca', 'faqs': [("Com augmentar l'ocupació d'un hotel en temporada baixa?", "Donant al viatger un motiu concret per venir fora de l'estiu, creant paquets amb experiències en lloc d'abaixar preus i comunicant-ho amb dos o tres mesos d'antelació a xarxes, newsletter i anuncis."), ('Com aconseguir més reserves directes sense dependre de Booking?', 'Amb un web ràpid i un motor de reserves senzill, un avantatge clar per reservar directament, una fitxa de Google cuidada i una newsletter a antics hostes, que sol ser el canal directe més rendible.'), ('Per què contractar una agència especialitzada en hotels a Mallorca?', "Perquè sap com es decideix una estada a l'illa, quins mercats viatgen a cada temporada i quins motius funcionen a l'hivern, i connecta contingut, xarxes, SEO i publicitat per aconseguir reserves directes.")]}],
}


# ---------------- Pàgines de projecte: repte i estratègia ----------------
CASE_STORY = {
    "mallorca-restaurant-week": {
        "challenge": "Mallorca Restaurant Week reuneix alguns dels restaurants més destacats de l'illa. Per a l'edició del 2026 hi havia dos objectius: donar a conèixer l'esdeveniment en conjunt i, alhora, que cada restaurant participant tingués el seu propi protagonisme.",
        "approach": "Vam plantejar una estratègia de xarxes socials que presentàs l'esdeveniment com un tot i donàs espai a cada restaurant, amb la seva cuina i la seva sala. La vam reforçar amb campanyes de Meta Ads planificades per arribar a més gent que els seguidors habituals de l'esdeveniment.",
        "did": ["Estratègia de xarxes socials per a l'edició del 2026", "Gestió de les xarxes de l'esdeveniment", "Planificació i gestió de campanyes a Meta Ads"],
    },
    "kno-ma": {
        "challenge": "Una barra omakase és una experiència difícil d'explicar en una pantalla: pocs seients, el xef al davant i un menú que es descobreix peça a peça. Kno-ma és l'única de Mallorca, i el repte era transmetre aquesta precisió i aquesta intimitat a qui encara no la coneix.",
        "approach": "Vam construir el contingut al voltant del detall: el producte, el xef treballant a la barra i cada peça explicada com un moment únic. Una mirada sòbria i acurada, coherent amb l'experiència que s'hi viu.",
        "did": ["Gestió de xarxes socials", "Creació de contingut"],
    },
    "izakaya": {
        "challenge": "Que qui encara no ha estat a Izakaya entengui, abans de reservar, què hi viurà: no només què s'hi menja, sinó l'ambient, el ritme i el caràcter d'un restaurant d'alta cuina japonesa a Palma.",
        "approach": "Vam crear contingut de foto i vídeo amb una mirada acurada i sensorial: plats com el tataki de tonyina o el sashimi, els còctels de la barra, el menjador i les persones que hi sopen. Imatges que transmeten la personalitat del restaurant abans del primer mos.",
        "did": ["Creació de contingut de foto i vídeo per a xarxes socials"],
    },
    "capitan-hook": {
        "challenge": "Un restaurant davant la mar amb dos públics molt diferents: el turista que és de vacances i el client local. Calia construir una presència digital sòlida i arribar a tots dos durant la temporada.",
        "approach": "Vam desenvolupar una estratègia de xarxes amb contingut propi centrat en allò que fa únic Capitan Hook: la terrassa vora la mar, els plats i l'ambient entre amics. Les campanyes de Meta Ads van dur aquest contingut a més gent al llarg de la temporada.",
        "did": ["Estratègia de xarxes socials", "Gestió de xarxes", "Creació de contingut", "Campanyes de Meta Ads durant la temporada"],
    },
    "burc": {
        "challenge": "La nostra feina es va centrar en la temporada d'estiu, quan més costa cridar l'atenció. El repte era guanyar visibilitat des del primer dia i mantenir-la tot l'estiu.",
        "approach": "Vam crear contingut propi amb allò que millor defineix Burc i el vam dur a més gent amb campanyes de Meta Ads. A més, vam mantenir al dia les seves fotos i la seva fitxa de Google i vam respondre les ressenyes, per reforçar la seva presència digital.",
        "did": ["Gestió de xarxes socials durant la temporada d'estiu", "Creació de contingut", "Campanyes de Meta Ads", "Actualització de fotos i de la fitxa de Google", "Resposta a ressenyes"],
    },
    "the-battle-of-stars": {
        "challenge": "Un torneig de golf solidari amb cares molt conegudes de l'esport, com Rafa Nadal o Luis Milla, i una causa al darrere: la lluita contra l'ELA i l'esclerosi múltiple. El repte era que el que passava al camp arribàs molt més enllà i que la causa guanyàs visibilitat.",
        "approach": "Vam plantejar la comunicació en tres moments: abans del torneig, durant i després. Vam explicar el torneig amb contingut que transmetia l'energia de l'esdeveniment i dels seus protagonistes, i el vam portar a les xarxes per donar més ressò a la causa.",
        "did": ["Comunicació digital abans, durant i després del torneig", "Creació de contingut", "Gestió de xarxes socials"],
    },
}
for _k, _v in CASE_STORY.items():
    CASES[_k].update(_v)


# ---------------- Página «Sobre Mar» ----------------
ABOUT_PAGE = {
 "title": "Mar Fàbregas, periodista i fundadora de Maar Studio Creativo",
 "description": "Mar Fàbregas és periodista i fundadora de Maar Studio Creativo, agència de màrqueting per a restaurants i hotels a Mallorca. Abans va treballar en màrqueting d'hotels de luxe com el St. Regis Mardavall.",
 "h1": "Mar Fàbregas",
 "crumb": "Sobre la Mar",
 "eyebrow": "Sobre la Mar",
 "lead": "Periodista i fundadora de Maar Studio Creativo, una agència de màrqueting per a restaurants i hotels a Mallorca.",
 "sections": [
  [
   "D'on vinc",
   "<p>Abans de fundar l'agència vaig treballar als departaments de màrqueting d'hotels de luxe, com el St. Regis Mardavall Mallorca Resort, i per a marques com Puro Group. Per això conec el sector des de dins: com es decideix, com es reserva i què necessita cada temporada.</p>"
  ],
  [
   "Mirada de periodista",
   "<p>Som periodista de formació, i això es nota en la manera com treball. Cerc la història de cada restaurant i de cada hotel, i l'explic bé, en el canal adequat i en l'idioma de cada client.</p>"
  ],
  [
   "Maar Studio Creativo",
   "<p>Maar Studio Creativo és una agència de màrqueting per a restaurants i hotels a Mallorca. Portam les xarxes socials, cream contingut propi de foto i vídeo, i gestionam campanyes a Meta Ads, butlletins i SEO local per a restaurants, hotels i agroturismes de l'illa. Hem treballat amb <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a>, <a href=\"/proyectos/burc/\">Burc</a> i <a href=\"/proyectos/the-battle-of-stars/\">The Battle of Stars</a>.</p><p>Som el teu equip de màrqueting extern: estratègia, contingut i resultats, des de Mallorca.</p>"
  ]
 ]
}
