# -*- coding: utf-8 -*-
"""Textos de la web. Edita aquí y ejecuta: python3 _build/build.py"""

SITE = {
    "name": "Maar Studio Creativo",
    "url": "https://maarstudiocreativo.com",
    # Año de fundación para la barra superior («Desde 2025»). PENDIENTE: confirmar con Mar.
    "founded": "2025",
    "phone": "+34 608 46 38 78",
    "email": "marfabregas@maarstudiocreativo.com",
    "whatsapp": "https://wa.me/34608463878?text=Hola%2C%20me%20gustar%C3%ADa%20hablar%20de%20mi%20proyecto%20con%20Maar%20Studio%20Creativo",
    "instagram": "https://www.instagram.com/maarstudio__/",
    "linkedin": "https://www.linkedin.com/in/marf%C3%A0bregas/",
    # Cookies: cuando quieras medir visitas o campañas, pega aquí los identificadores.
    # Con alguno relleno, la web muestra el banner de consentimiento y solo carga la herramienta si la persona acepta.
    "ga4_id": "G-K8MMYQFXBG",          # Google Analytics 4, por ejemplo "G-XXXXXXXXXX"
    "meta_pixel_id": "",   # Meta Pixel, por ejemplo "123456789012345"
    # Ubicación para Google (schema): localidad y código postal, sin calle. Zona de trabajo: toda Mallorca.
    "locality": "Son Servera", "postal_code": "07550", "geo": (39.6206, 3.3606),
    "same_as": ["https://www.instagram.com/maarstudio__/", "https://www.linkedin.com/in/marf%C3%A0bregas/", "https://www.sortlist.es/agency/maar-studio-creativo"],
}

NAV_SERVICES = [
    ("/redes-sociales-contenido-influencers/#redes", "Gestión de redes sociales"),
    ("/redes-sociales-contenido-influencers/#contenido", "Creación de contenido"),
    ("/publicidad-online/", "Meta Ads y Google Ads"),
    ("/seo-local/", "SEO"),
]

FOOTER_ABOUT = ("Agencia de marketing para restaurantes y hoteles en Mallorca. "
                "Contenido, redes sociales, publicidad online y SEO local con una sola estrategia.")

CTA = {
    "title": "Trabajemos juntos",
    "text": "Trabajamos con un número limitado de proyectos para dedicar a cada uno el tiempo que merece. ",
}

ABOUT = {
    "title": "Una periodista detrás de cada proyecto",
    "html": ("<p>Maar Studio Creativo nace de la ilusión de Mar Fàbregas, periodista de formación. Antes de fundar el estudio, "
             "trabajó en los departamentos de marketing de hoteles de lujo, como St. Regis Mardavall Mallorca Resort, y para marcas como Puro Group. "
             "Conoce el sector desde dentro: cómo se decide, cómo se reserva y qué necesita cada temporada.</p>"
             "<p>Esa mirada de periodista es la base del estudio: encontrar la historia de cada negocio y contarla bien, "
             "en el canal adecuado y en el idioma de cada cliente. Por eso trabajamos con una agenda limitada "
             "y nos implicamos en todo lo que necesita cada proyecto, desde que alguien descubre el restaurante o el hotel hasta que reserva y vuelve.</p>"),
    "schema": "Periodista y fundadora de Maar Studio Creativo, agencia de marketing para restaurantes y hoteles en Mallorca. Antes trabajó en los departamentos de marketing de hoteles de lujo, como St. Regis Mardavall Mallorca Resort, y para marcas como Puro Group.",
}

# Datos legales del titular (aviso legal y privacidad).
LEGAL = {"titular": "Maria del Mar Fàbregas Valls", "nif": "41624839Z", "domicilio": "Carrer d'Eivissa, 45, 07550 Son Servera (Illes Balears)"}

# ---------------- Casos ----------------
CASES = {
    "mallorca-restaurant-week": {
        "name": "Mallorca Restaurant Week", "tag": "Restauración · Los mejores restaurantes de Mallorca",
        "tagline": "Uno de los grandes encuentros gastronómicos de la isla, con una selección de los restaurantes más destacados de Mallorca.",
        "text": "Para la edición de 2026 gestionamos toda la presencia digital: estrategia en redes sociales, planificación y gestión de campañas en Meta Ads. Una comunicación pensada para ampliar el alcance del evento y llevar a cada restaurante participante a su público.",
        "services": "estrategia de redes sociales, gestión de redes y Meta Ads",
        "photos": [("mallorca-restaurant-week-vieira", "Vieira emplatada en un restaurante de Mallorca Restaurant Week"),
                   ("mallorca-restaurant-week-plato", "Plato de pescado crudo con salsa amarilla en Mallorca Restaurant Week"),
                   ("mallorca-restaurant-week-restaurante", "Interior de un restaurante participante en Mallorca Restaurant Week 2026")],
    },
    "kno-ma": {
        "name": "Kno-ma", "tag": "Restauración · Barra omakase",
        "tagline": "La única barra omakase de Mallorca.",
        "text": "Gestionamos sus redes sociales y creamos su contenido, con una mirada que transmite la precisión y la intimidad de una experiencia omakase: pocos asientos, el chef delante y cada pieza contada como un momento único.",
        "services": "gestión de redes sociales y creación de contenido",
        "photos": [("kno-ma-nigiri-caviar", "Nigiri de atún con caviar en Kno-ma, barra omakase en Mallorca"),
                   ("kno-ma-barra-omakase", "Chef en la barra omakase de Kno-ma en Mallorca"),
                   ("kno-ma-atun-toro", "Detalle de atún toro en Kno-ma, omakase en Mallorca"),
                   ("kno-ma-nigiri", "Nigiri servido sobre piedra en Kno-ma")],
    },
    "izakaya": {
        "name": "Izakaya", "tag": "Restauración · Alta cocina japonesa en Palma",
        "tagline": "Alta gastronomía japonesa en el corazón de Palma.",
        "text": "Creamos un universo de contenido que transmite la experiencia de Izakaya con una mirada cuidada y sensorial: no solo los platos, sino el carácter, el ritmo y la personalidad del restaurante antes del primer bocado.",
        "services": "creación de contenido de foto y vídeo para redes",
        "photos": [("izakaya-palma-cena", "Clienta cenando en el restaurante Izakaya de Palma"),
                   ("izakaya-palma-tataki-atun", "Tataki de atún del restaurante japonés Izakaya en Palma"),
                   ("izakaya-palma-restaurante", "Comedor del restaurante japonés Izakaya en Palma"),
                   ("izakaya-palma-coctel", "Cóctel de autor en la barra de Izakaya Palma")],
    },
    "capitan-hook": {
        "name": "Capitan Hook", "tag": "Restauración · Frente al mar",
        "tagline": "Gastronomía con el mar como telón de fondo.",
        "text": "Desarrollamos la estrategia de redes sociales, creamos el contenido y gestionamos las campañas de Meta Ads durante la temporada, para construir una presencia digital sólida y llegar tanto al turista como al cliente local.",
        "services": "estrategia y gestión de redes, creación de contenido y Meta Ads",
        "photos": [("capitan-hook-ensalada", "Ensalada y copa de vino blanco en Capitan Hook, Mallorca"),
                   ("capitan-hook-aperol-terraza", "Amigas brindando con Aperol en la terraza de Capitan Hook, Mallorca"),
                   ("capitan-hook-wrap", "Wrap recién servido en Capitan Hook"),
                   ("capitan-hook-terraza-mar", "Clienta con sombrero comiendo en la terraza de Capitan Hook junto al mar")],
    },
    "burc": {
        "name": "Burc", "tag": "Restauración · Temporada de verano",
        "tagline": "Donde la gastronomía y el verano se encuentran.",
        "text": "Gestionamos su presencia en redes sociales durante la temporada de verano, con contenido propio y campañas de Meta Ads para ampliar su alcance y reforzar su presencia digital.",
        "services": "gestión de redes, creación de contenido y Meta Ads",
        "photos": [("burc-mallorca-nachos", "Clienta probando unos nachos en Burc"),
                   ("burc-mallorca-alitas", "Clienta comiendo alitas en el restaurante Burc, Mallorca"),
                   ("burc-mallorca-mesa", "Mesa para compartir con alitas, nachos y gyozas en Burc"),
                   ("burc-mallorca-bocadillo", "Bocadillo con cebolla crujiente y cóctel en Burc")],
    },
    "nou": {
        "name": "Nou", "tag": "Restauración · Hamburguesería",
        "tagline": "Una hamburguesería con identidad propia.",
        "text": "Creamos su universo de contenido y gestionamos campañas de Meta Ads, con una comunicación visual coherente con la marca y orientada a ampliar su presencia y su alcance.",
        "services": "creación de contenido y Meta Ads",
        "photos": [("nou-hamburgueseria-hamburguesa", "Hamburguesa con queso y patatas de la hamburguesería Nou"),
                   ("nou-hamburgueseria-tacos", "Tacos servidos en Nou"),
                   ("nou-hamburgueseria-clienta", "Clienta comiendo un taco en Nou"),
                   ("nou-hamburgueseria-postre", "Postre en copa en la terraza de Nou")],
    },
    "yaa-yogurt": {
        "name": "Yaa Yogurt", "tag": "Restauración · Yogur helado",
        "tagline": "Color, fruta y verano en cada tarrina.",
        "text": "Creamos el contenido fotográfico para su web y su carta: producto, color y momentos de verano junto al mar, con imágenes pensadas para abrir el apetito a primera vista.",
        "services": "creación de contenido para web y carta",
        "photos": [("yaa-yogurt-copas", "Dos tarrinas de yogur helado de Yaa Yogurt con fruta y nubes"),
                   ("yaa-yogurt-frozen", "Chica comiendo yogur helado de Yaa Yogurt"),
                   ("yaa-yogurt-amigas-mar", "Amigas con batidos de Yaa Yogurt en las rocas junto al mar en Mallorca"),
                   ("yaa-yogurt-cucurucho", "Chica con un cucurucho de Yaa Yogurt")],
    },
    "the-battle-of-stars": {
        "name": "The Battle of Stars", "tag": "Evento deportivo · Golf solidario",
        "tagline": "Cuando el deporte se une por algo más grande.",
        "text": "Desarrollamos y gestionamos la comunicación digital antes, durante y después del torneo, con una narrativa de contenido que trasladó la energía del evento a redes y dio visibilidad a la lucha contra la ELA y la esclerosis múltiple.",
        "services": "comunicación digital, creación de contenido y gestión de redes",
        "photos": [("the-battle-of-stars-rafa-nadal", "Rafa Nadal en el green durante The Battle of Stars en Mallorca"),
                   ("the-battle-of-stars-luis-milla", "Luis Milla en The Battle of Stars, torneo solidario de golf"),
                   ("the-battle-of-stars-golf-equipo", "Abdón y otros participantes celebrando en el green de The Battle of Stars"),
                   ("the-battle-of-stars-campo-son-servera", "Buggy en el campo de golf de Son Servera durante The Battle of Stars")],
    },
    "sa-roqueta": {
        "name": "Sa Roqueta", "tag": "Moda · Boutique mediterránea",
        "tagline": "Boutique familiar inspirada en el Mediterráneo.",
        "text": "Desarrollamos su universo de contenido y gestionamos sus redes, con una narrativa visual que refleja el carácter mediterráneo de la marca, su estilo y su manera de entender la moda.",
        "services": "creación de contenido y gestión de redes",
        "photos": [("sa-roqueta-playa", "Sesión de moda de Sa Roqueta junto al mar en Mallorca"),
                   ("sa-roqueta-boutique", "Fachada de la boutique Sa Roqueta"),
                   ("sa-roqueta-moda", "Modelo con camisa de rayas de Sa Roqueta"),
                   ("sa-roqueta-playa-moda", "Modelo con pantalón estampado en una playa de piedras")],
    },
}

PROJECTS = {
    "title": "Proyectos de marketing para restaurantes y hoteles en Mallorca | Maar Studio Creativo",
    "description": "Proyectos de contenido, redes sociales y Meta Ads de Maar Studio Creativo para restaurantes, eventos y marcas de Mallorca.",
    "h1": "Proyectos",
    "lead": "Restaurantes, eventos y marcas de Mallorca con los que hemos trabajado. Cada proyecto, con una historia y un objetivo diferentes.",
    "order": ["mallorca-restaurant-week", "kno-ma", "izakaya", "capitan-hook", "yaa-yogurt", "burc", "the-battle-of-stars"],
}

# ---------------- Precios ----------------
P_REDES = 400
P_SESION = 350
P_INFLUENCERS = 400
P_ADS = 350
P_SEO_MES = 400
P_SEO_PUESTA = 400
P_PACK = 900

# ---------------- Inicio ----------------
HOME = {
    "title": "Agencia de marketing para restaurantes y hoteles en Mallorca | Maar Studio Creativo",
    "description": "Agencia de marketing para restaurantes y hoteles en Mallorca. Contenido, redes sociales, Meta Ads, Google Ads, SEO local e influencers, con una periodista al frente.",
    "slogan": "Agencia de marketing para restaurantes y hoteles en Mallorca",
    "eyebrow": "Agencia de marketing boutique · Mallorca",
    "h1": "Agencia de marketing para restaurantes y hoteles en Mallorca",
    "h1_html": "Agencia de marketing para restaurantes y hoteles en Mallorca",
    "lead": "Para que seas la primera opción, tanto para el turista que planea su viaje como para quien busca dónde cenar esta noche.",
    "poster": "mallorca-restaurant-week-palma-catedral",
    "poster_alt": "Mujer con una copa de vino frente a la Catedral de Palma, Mallorca",
    # Coloca aquí los vídeos de portada cuando los tengas (MP4, sin sonido).
    "video": {"mobile": "/assets/video/portada-movil-1080.mp4"},
    "answer": ("<strong>Maar Studio Creativo</strong> es una agencia de marketing para restaurantes y hoteles en Mallorca. "
               "Trabajamos con restaurantes, hoteles y agroturismos: contenido, redes sociales, Meta Ads, Google Ads y SEO "
               "para que te elijan antes de llegar."),
    "sectors_title": "Especialistas en hostelería",
    "marquee": ["Restaurantes", "Hoteles", "Agroturismos", "Mallorca"],
    "sectors": [
        {"title": "Restaurantes", "href": "/restaurantes/", "more": "Marketing para restaurantes", "image": ("izakaya-palma-cena", "Clienta cenando en el restaurante Izakaya de Palma"),
         "text": "Restaurantes de autor, con concepto o pequeños grupos que quieren llenar mesas en temporada alta y baja: con el turista en verano y con el cliente local todo el año."},
        {"title": "Hoteles y agroturismos", "href": "/hoteles-y-agroturismos/", "more": "Marketing para hoteles y agroturismos", "image": ("mallorca-restaurant-week-palma-catedral", "Terraza con vistas a la Catedral de Palma"),
         "text": "Hoteles y agroturismos que quieren más reservas directas y una imagen a la altura de la experiencia que ofrecen."},
    ],
    "services_title": "Encuentra lo que buscas en una sola agencia",
    "services_lead": "Contenido, redes, publicidad y SEO local con una sola estrategia y un solo interlocutor.",
    "services": [
        {"title": "Gestión de redes sociales", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"Desde {P_REDES} €/mes",
         "text": "Estrategia, calendario, publicaciones y stories en Instagram y TikTok, con informe mensual.",
         "items": ["Estrategia anual o por temporada", "Calendario de publicaciones", "Publicaciones, reels y stories", "Gestión de la comunidad", "Informe mensual"], "image": ("capitan-hook-aperol-terraza", "Amigas brindando con Aperol en la terraza de Capitan Hook, Mallorca")},
        {"title": "Creación de contenido", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"Desde {P_SESION} €",
         "text": "Fotógrafos y videógrafos para cada proyecto. Redes, web y anuncios para tu hotel o restaurante en Mallorca.",
         "items": ["Dirección creativa", "Fotografía y vídeo para tu negocio", "Reels y formatos en tendencia", "Influencers y prensa"], "image": ("kno-ma-nigiri-caviar", "Nigiri de atún con caviar en Kno-ma, barra omakase en Mallorca")},
        {"title": "Meta Ads y Google Ads", "href": "/publicidad-online/", "price": f"Desde {P_ADS} €/mes",
         "text": "Campañas orientadas a reservas, llamadas y visitas.",
         "items": ["Meta Ads: Instagram y Facebook", "Google Ads", "Anuncios con contenido propio", "Medición de reservas"], "image": ("burc-mallorca-mesa", "Mesa para compartir con alitas, nachos y gyozas en Burc")},
        {"title": "SEO", "href": "/seo-local/", "price": f"Desde {P_SEO_MES} €/mes",
         "text": "Ficha de Google, reseñas, web y contenido para aparecer en Google Maps y en las respuestas de la inteligencia artificial.",
         "items": ["Ficha de Google al día", "Estrategia de reseñas", "Web y datos estructurados", "Visibilidad en la IA"], "image": ("mallorca-restaurant-week-palma-catedral", "Terraza con vistas a la Catedral de Palma, SEO local en Mallorca")},
    ],
    "why_title": "Lo que nos hace diferentes",
    "why": [
        ("Somos de Mallorca.", "Conocemos la isla, su cultura y sus temporadas."),
        ("Mirada de periodista.", "Buscamos la historia de tu negocio y la contamos como merece."),
        ("Experiencia en el sector.", "Hemos trabajado para hoteles de lujo y restaurantes de referencia de la isla, incluso con estrellas Michelin."),
        ("Todo lo que necesitas.", "Contenido, redes, publicidad y SEO local con una visión 360° y un solo interlocutor."),
        ("Agenda limitada.", "Trabajamos con un número limitado de proyectos para dedicar a cada uno el tiempo que merece."),
        ("En el idioma de tus clientes.", "Castellano, catalán e inglés, y traductores profesionales para alemán, francés u otros mercados."),
    ],
    "steps_title": "Un proceso claro, de principio a fin",
    "steps_lead": "Cada proyecto empieza por entender tu negocio, no por publicar.",
    "steps": [
        ("Conocernos", "Una primera llamada para entender tu negocio, tus clientes y tus objetivos anuales o de temporada."),
        ("Estrategia", "Definimos mensajes, canales, calendario y presupuesto, con objetivos medibles."),
        ("Producción", "Sesiones con nuestros fotógrafos y videógrafos, textos, campañas y acciones con creadores o prensa."),
        ("Medir y ajustar", "Informes claros cada mes y ajustes según los resultados."),
    ],
    "why_text": "Somos de aquí, y eso se nota. Vivimos Mallorca todo el año, conocemos su cultura y su ritmo, y contamos la historia de cada negocio con una estrategia hecha a medida.",
    "social_tabs": [
        ("Estrategia y comunidad", "Una estrategia anual o por temporada para saber qué contar en cada momento, con publicaciones, stories y gestión de tu comunidad con la voz de tu marca.", "instagram-maar-studio", "Perfil de Instagram de Maar Studio Creativo"),
        ("Fotografía", "Sesiones en tu restaurante u hotel: platos, espacios, equipo y clientes, con una mirada editorial.", "capitan-hook-postre", "Postre con galleta servido en Capitan Hook, Mallorca"),
        ("Vídeo y reels", "Reels y formatos en tendencia que transmiten el ritmo y la experiencia de tu negocio antes de la llegada.", "video:reels-maar-studio", "Reel grabado por Maar Studio Creativo para un restaurante de Mallorca"),
    ],
    "services_heading": ("Una agencia", "que es parte de tu equipo."),
    "hero_bg_why": ("mallorca-restaurant-week-palma-catedral", "Terraza con vistas a la Catedral de Palma"),
    "hero_bg_services": ("izakaya-palma-lamparas", "Lámparas de papel en el comedor de Izakaya Palma"),
    "steps_images": [("maar-studio-oficina", "Moodboard y planificación de contenido en el estudio de Maar Studio Creativo"), ("izakaya-palma-pescado-fresco", "Pescado fresco sobre fondo dorado, sesión de fotografía gastronómica en Palma"), ("capitan-hook-amigas-brindis", "Amigas brindando en la terraza de Capitan Hook, contenido para redes sociales")],
    "clients": ["Mallorca Restaurant Week", "Izakaya", "Capitan Hook", "Kno-ma", "Burc", "Yaa Yogurt", "The Battle of Stars"],
    "panels": [
        ("Restaurantes", "Restauración", "Restaurantes de autor y con concepto que quieren llenar mesas en temporada alta y baja.", "/restaurantes/", "restaurante-mallorca-comedor", "Comedor con biblioteca y sofás de terciopelo del restaurante Botánic, Mallorca"),
        ("Hoteles", "Hoteles con identidad", "Hoteles que quieren más reservas directas y una imagen que transmita la esencia de Mallorca y la experiencia que ofrecen.", "/hoteles-y-agroturismos/", "", "Hotel en Mallorca"),
        ("Agroturismos", "La esencia de Mallorca", "Agroturismos que quieren contar la cultura de la isla, su paisaje y su cocina, de la mano de quien es de aquí.", "/hoteles-y-agroturismos/", "", "Agroturismo en Mallorca"),
        ("Eventos", "Todo tipo de eventos", "Gastronómicos, deportivos, corporativos o privados, como The Battle of Stars, contados antes, durante y después.", "/proyectos/", "", "Torneo The Battle of Stars en Mallorca"),
    ],
    "welcome": "Un estudio creativo donde la estrategia se encuentra con la hospitalidad de Mallorca.",
    "promises": [
        ("Hoteles", "Hacemos que te vean antes de llegar.", "/hoteles-y-agroturismos/"),
        ("Restaurantes", "Hacemos que te elijan todo el año: que el turista que llega te descubra y el cliente residente te recuerde.", "/restaurantes/"),
    ],
    "social_title": "Descubre nuestras redes",
    "social_lead": "Descubre más de nuestro día a día.",
    "cases_title": "Proyectos recientes",
    "about_label": "Quién está detrás",
    "about_line": "Nos integramos como tu equipo interno. De tú a tú, todos los días.",
    "wide_image": ("mallorca-restaurant-week-vieira", "Vieira emplatada en un restaurante de Mallorca"),
    "welcome_title": "Marketing con alma de periodista",
    "cases_lead": "Algunos de los negocios con los que hemos trabajado en Mallorca.",
    "cases": ["mallorca-restaurant-week", "kno-ma", "izakaya", "capitan-hook", "yaa-yogurt", "the-battle-of-stars"],
    "faqs": [
        ("¿Qué hace Maar Studio Creativo?",
         "Somos una agencia de marketing para restaurantes y hoteles en Mallorca. Creamos contenido, gestionamos redes sociales, hacemos campañas en Meta Ads y Google Ads, trabajamos el SEO local y organizamos acciones con influencers y prensa."),
        ("¿Con qué tipo de negocios trabajáis?",
         "Con restaurantes de autor y grupos de restauración, hoteles, agroturismos y eventos de Mallorca."),
        ("¿En qué zona trabajáis?",
         "En toda Mallorca. Las sesiones de foto y vídeo las hacemos en tu negocio, y el resto del trabajo se coordina en persona o en remoto."),
        ("¿En qué idiomas trabajáis?",
         "Trabajamos en castellano, catalán e inglés, y contamos con traductores profesionales para alemán, francés u otros idiomas que necesiten tus clientes."),
        ("¿Cuánto cuesta trabajar con Maar Studio Creativo?",
         "Depende del servicio. Tras una primera llamada te preparamos un presupuesto cerrado según tus necesidades."),
        ("¿Por qué tenéis la agenda limitada?",
         "Porque sabemos lo que es un trato impersonal y no nos gusta. Preferimos conocer a fondo cada negocio y estar presentes de verdad, para que cada cliente tenga una estrategia propia y un trato directo."),
    ],
}

# ---------------- Landings ----------------
LANDINGS = [
{
    "path": "/restaurantes/", "crumb": "Restaurantes", "eyebrow": "Agencia de marketing para restaurantes",
    "hero": "atun-rojo-restaurante-mallorca", "hero_alt": "Lomo de atún rojo sobre tabla, fotografía gastronómica para restaurantes en Mallorca",
    "title": "Agencia de marketing para restaurantes en Mallorca | Maar Studio Creativo",
    "description": "Agencia de marketing para restaurantes en Mallorca: marketing gastronómico, fotografía y vídeo de tus platos, redes sociales, Meta Ads, Google Ads y SEO local.",
    "h1": "Marketing para restaurantes en Mallorca",
    "service_type": "Marketing para restaurantes", "audience": "Restaurantes",
    "answer": ("Somos una agencia de marketing para restaurantes y hoteles en Mallorca. Ayudamos a restaurantes a llenar mesas en temporada alta y baja con marketing gastronómico: "
               "hacemos la fotografía y el vídeo de sus platos, gestionamos sus redes, lanzamos campañas en Meta Ads y Google Ads y cuidamos su posicionamiento en Google, "
               "para que sean la primera opción tanto del turista como de quien busca dónde cenar esta noche."),
    "sections": [
        {"title": "Lo que vemos cada temporada", "id": "retos",
         "html": "<p>La restauración en Mallorca vive una temporada intensa y un invierno largo. Los buenos restaurantes compiten con cientos de opciones, el turista decide en Google Maps o en Instagram en pocos minutos y el cliente local necesita que le recuerden, una y otra vez, que puede volver.</p>",
         "list": ["Depender solo del turista y notar demasiado la temporada baja.",
                  "Una ficha de Google con reseñas sin responder o fotos antiguas.",
                  "Redes sin tiempo para publicar con constancia ni con calidad.",
                  "Anuncios que se lanzan sin estrategia y sin medir reservas."]},
        {"title": "Por qué una agencia especializada en restaurantes", "id": "especialistas",
         "html": "<p>Un restaurante no se comunica como una tienda o una clínica. Se vende una experiencia que el cliente todavía no ha vivido, y la decisión se toma en minutos, entre Instagram, Google Maps y las reseñas.</p><p>Nuestro trabajo se centra en la restauración y la hotelería de Mallorca. Lo hemos hecho para <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a> y <a href=\"/proyectos/burc/\">Burc</a>, y Mar Fàbregas trabajó antes para restaurantes de referencia de la isla, algunos con estrella Michelin.</p>"},
        {"title": "Qué hacemos por tu restaurante", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Gestión de redes sociales", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"Desde {P_REDES} €/mes",
              "text": "Constancia y calidad para unas redes que representen tu negocio: calendario anual o de temporada, publicaciones, stories e informe mensual."},
             {"title": "Creación de contenido", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"Desde {P_SESION} €",
              "text": "Fotógrafos y videógrafos elegidos para cada ocasión, según tu estilo y el objetivo de cada sesión: platos, equipo, ambiente y clientes."},
             {"title": "Publicidad online", "href": "/publicidad-online/", "price": f"Desde {P_ADS} €/mes",
              "text": "Campañas en Meta Ads y Google Ads para llegar a quien está cerca y con ganas de reservar, también al cliente local en invierno."},
             {"title": "SEO local", "href": "/seo-local/", "price": f"Desde {P_SEO_MES} €/mes",
              "text": "Posicionamiento en Google y Google Maps: web optimizada, ficha al día, reseñas y contenido para aparecer cuando buscan dónde comer en tu zona."},
         ]},
        {"title": "Que la inteligencia artificial recomiende tu restaurante", "id": "ia",
         "html": "<p>Cada vez más gente pregunta a ChatGPT, Gemini o al propio Google dónde cenar en Mallorca. Estas herramientas recomiendan a partir de lo que encuentran sobre ti: tu web, tu ficha de Google, tus reseñas y lo que se publica de tu restaurante.</p><p>Trabajamos todas esas piezas a la vez, con información clara, coherente y en varios idiomas, para que tu restaurante sea una respuesta fiable cuando alguien pregunta.</p>"},
        {"title": "Influencers para tu restaurante", "id": "influencers",
         "html": "<p>Como periodistas, sabemos qué hace que una apertura, un nuevo menú o un chef despierten interés. Organizamos visitas de creadores de contenido y elegimos perfiles con público real en Mallorca, no solo con muchos seguidores.</p>"},
    ],
    "cases_title": "Restaurantes con los que hemos trabajado",
    "cases": ["mallorca-restaurant-week", "kno-ma", "izakaya", "capitan-hook", "burc", "yaa-yogurt"],
    "related": [
        {"title": "Hoteles y agroturismos", "href": "/hoteles-y-agroturismos/", "text": "Si tu restaurante forma parte de un hotel o agroturismo, mira cómo trabajamos con alojamientos."},
        {"title": "Redes sociales y contenido", "href": "/redes-sociales-contenido-influencers/", "text": "Cómo planificamos el contenido y las redes de un restaurante durante todo el año."},
        {"title": "SEO local", "href": "/seo-local/", "text": "Qué necesita tu restaurante para aparecer en Google, en Google Maps y en las respuestas de la IA."},
    ],
    "faqs": [
        ("¿Cómo puede un restaurante de Mallorca conseguir más clientes en temporada baja?",
         "Hablando también al cliente local: contenido que muestre el restaurante en invierno, campañas en Meta Ads dirigidas a la gente de la zona, menús o eventos de temporada baja y un buen posicionamiento SEO para aparecer cuando buscan dónde comer cerca."),
        ("¿Cuánto cuesta el marketing para un restaurante en Mallorca?",
         "Depende del servicio. Tras una primera llamada te preparamos un presupuesto cerrado según tus necesidades."),
        ("¿Qué es mejor para un restaurante, Instagram o Google?",
         "Los dos, porque cumplen funciones distintas. Instagram despierta las ganas y construye marca; Google Maps es donde se decide la reserva en el momento. Lo ideal es que el contenido que creamos sirva para ambos."),
        ("¿Cómo consigo que ChatGPT o Gemini recomienden mi restaurante?",
         "Con una web clara y bien estructurada, una ficha de Google completa, buenas reseñas respondidas y menciones en medios y guías. Son las fuentes que consultan las herramientas de inteligencia artificial, y las trabajamos dentro de nuestro servicio de SEO."),
        ("¿Por qué contratar una agencia de marketing especializada en restaurantes?",
         "Porque sabe cómo se decide una reserva, qué pesan Google Maps y las reseñas y cómo cambia el público entre el verano y el invierno en Mallorca. Así no hay que explicarle el negocio desde cero."),
        ("¿Hacéis las fotos y los vídeos vosotros?",
         "Sí. Contamos con fotógrafos y videógrafos para cada proyecto y hacemos las sesiones en tu restaurante, con platos, equipo, ambiente y clientes, pensadas para redes, web, Google y anuncios."),
    ],
},
{
    "path": "/hoteles-y-agroturismos/", "crumb": "Hoteles y agroturismos", "eyebrow": "Agencia de marketing para hoteles",
    "title": "Agencia de marketing para hoteles y agroturismos en Mallorca | Maar Studio Creativo",
    "description": "Agencia de marketing para hoteles y agroturismos en Mallorca: contenido, redes, newsletters, Google Ads, SEO, influencers y prensa para más reservas directas.",
    "h1": "Marketing para hoteles y agroturismos en Mallorca",
    "service_type": "Marketing hotelero", "audience": "Hoteles y agroturismos",
    "hero": "mar-fabregas-maar-studio-revista", "hero_alt": "Mar Fàbregas, fundadora de Maar Studio Creativo, revisando una revista en el estudio",
    "og": "mar-fabregas-maar-studio-revista",
    "answer": ("Somos una agencia de marketing para restaurantes y hoteles en Mallorca. Ayudamos a hoteles y agroturismos a conseguir más reservas directas "
               "y a llenar también la temporada media y baja, contando lo que los hace únicos: su historia, su entorno y su manera de vivir la isla. "
               "Contenido, redes, newsletters, Google Ads, SEO, influencers y prensa, con la experiencia de haber trabajado para hoteles de lujo de Mallorca."),
    "sections": [
        {"title": "Conocemos el sector desde dentro", "id": "experiencia",
         "html": "<p>Antes de fundar Maar Studio Creativo, Mar Fàbregas trabajó en comunicación y marketing para empresas hoteleras de lujo y para la restauración de Mallorca. Sabemos cómo se decide una estancia, cuánto pesan las OTA y qué espera el huésped que busca algo con identidad propia.</p><p>Hablamos el idioma de tus huéspedes: castellano, catalán e inglés, y trabajamos con traductores profesionales para alemán, francés u otros mercados.</p>"},
        {"title": "Qué hacemos por tu hotel", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Gestión de redes sociales", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"Desde {P_REDES} €/mes",
              "text": "Redes que transmiten lo que se vive en tu hotel y en Mallorca. Porque no es solo un hotel: es una experiencia y un destino."},
             {"title": "Creación de contenido", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"Desde {P_SESION} €",
              "text": "Fotografía y vídeo de habitaciones, gastronomía, entorno y experiencias, para redes, web, newsletters y anuncios."},
             {"title": "Publicidad online", "href": "/publicidad-online/", "price": f"Desde {P_ADS} €/mes",
              "text": "Campañas en Google Ads y Meta Ads para captar reservas directas en los mercados y meses que más lo necesitas."},
             {"title": "SEO local", "href": "/seo-local/", "price": f"Desde {P_SEO_MES} €/mes",
              "text": "Posicionamiento en Google y Google Maps: web optimizada, ficha, reseñas y contenido para aparecer cuando buscan dónde alojarse en tu zona de Mallorca."},
         ]},
        {"title": "Newsletters para huéspedes", "id": "newsletters",
         "html": "<p>Tus antiguos huéspedes son tu mejor público. Preparamos newsletters cuidadas, en su idioma, con novedades de temporada, experiencias y motivos para volver a reservar directamente contigo, sin pasar por una OTA. Y te ayudamos a que nuevos huéspedes se suscriban para seguir en contacto con tu hotel.</p>"},
        {"title": "Marketing para agroturismos en Mallorca", "id": "agroturismos",
         "html": "<p>Cada vez más agroturismos abren todo el año. Para llenarlos fuera del verano hay que contar lo que los hace únicos: la esencia de Mallorca, su cultura, el paisaje, la cocina de producto, la calma y experiencias como el senderismo, el ciclismo o la gastronomía.</p>",
         "list": ["Contenido que enseña el agroturismo en cada estación, no solo en agosto.",
                  "Optimización SEO para búsquedas como «agroturismo en Mallorca con piscina» o «hotel rural en la Serra de Tramuntana».",
                  "Campañas en los mercados que viajan en primavera y otoño.",
                  "Colaboraciones con creadores y medios de viaje y gastronomía."]},
        {"title": "Influencers y prensa de viajes", "id": "prensa",
         "html": "<p>Como periodistas, preparamos notas de prensa, viajes de medios y visitas de creadores de contenido de viajes. Buscamos apariciones que generen reservas y menciones de calidad, que además ayudan a que Google y la inteligencia artificial recomienden tu hotel.</p>"},
    ],
    "related": [
        {"title": "Restaurantes", "href": "/restaurantes/", "text": "Si tu hotel tiene restaurante abierto al público, también nos ocupamos de él."},
        {"title": "Hoteles en temporada baja", "href": "/blog/hoteles-mallorca-temporada-baja/", "text": "Guía para llenar tu hotel o agroturismo fuera del verano y conseguir más reservas directas."},
        {"title": "Cómo elegir agencia", "href": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "text": "Qué mirar y qué preguntar antes de contratar una agencia de marketing para tu hotel."},
    ],
    "cta_title": "¿Preparamos tu próxima temporada?",
    "cta_text": "El invierno es el mejor momento para crear contenido, ordenar tu ficha de Google y planificar campañas. Hablemos.",
    "faqs": [
        ("¿Cómo puede un hotel de Mallorca conseguir más reservas directas?",
         "Con una web y una ficha de Google cuidadas, contenido propio que transmita la experiencia, newsletters a antiguos huéspedes, campañas en Google Ads y Meta Ads dirigidas a sus mercados y apariciones en medios y creadores de viajes. Todo enlazado para que el huésped reserve en tu web y no en una OTA."),
        ("¿Trabajáis con agroturismos?",
         "Sí. Los agroturismos son uno de los negocios en los que nos especializamos, sobre todo los que abren fuera del verano y necesitan llegar a viajeros de primavera, otoño e invierno."),
        ("¿Por qué contratar una agencia de marketing especializada en hoteles?",
         "Porque conoce cómo se decide una estancia, cuánto pesan las OTA y qué mercados viajan en cada temporada en Mallorca, y conecta contenido, redes, SEO y publicidad para que la reserva acabe en tu web."),
        ("¿Qué experiencia tenéis con hoteles?",
         "Mar Fàbregas, fundadora del estudio, ha trabajado en comunicación y marketing para empresas hoteleras de lujo de Mallorca antes de crear Maar Studio Creativo."),
        ("¿Por qué una agencia de Mallorca para comunicar mi hotel?",
         "Porque somos de aquí. Conocemos y respetamos la cultura de Mallorca, su paisaje, su cocina y sus tradiciones, y sabemos que un hotel no es solo un lugar donde dormir: es la puerta de entrada a una experiencia en la isla. Contamos tu hotel desde ese conocimiento, con autenticidad y sin tópicos."),
        ("¿En qué idiomas hacéis el contenido para hoteles?",
         "En castellano, catalán e inglés, y con traductores profesionales para alemán, francés u otros idiomas. Adaptamos el tono a cada mercado."),
    ],
},
{
    "path": "/redes-sociales-contenido-influencers/", "crumb": "Redes sociales, contenido e influencers", "eyebrow": "Servicio", "is_service": True,
    "title": "Redes sociales y contenido para restaurantes y hoteles | Maar Studio Creativo",
    "description": f"Gestión de redes desde {P_REDES} €/mes, fotografía y vídeo gastronómico, influencers y prensa para restaurantes y hoteles en Mallorca.",
    "h1": "Redes sociales, contenido e influencers para restaurantes y hoteles en Mallorca",
    "service_type": "Gestión de redes sociales, creación de contenido y marketing de influencers",
    "og": "capitan-hook-clienta", "hero": "capitan-hook-clienta", "hero_alt": "Clienta sirviéndose en una mesa de Capitan Hook, contenido para redes sociales en Mallorca",
    "answer": (f"Como agencia de marketing para restaurantes y hoteles en Mallorca, creamos fotos y vídeos propios, gestionamos Instagram y TikTok y organizamos colaboraciones con influencers y prensa "
               f"para restaurantes, hoteles y agroturismos de Mallorca. La gestión de redes sociales empieza en {P_REDES} € al mes."),
    "sections": [
        {"title": "Creación de contenido", "id": "contenido", "image": ("izakaya-palma-sashimi", "Sashimi con flores comestibles en Izakaya Palma, fotografía de Maar Studio Creativo"),
         "html": "<p>Contamos con fotógrafos y videógrafos para cada proyecto, elegidos según el estilo de tu negocio. Para restaurantes, hacemos fotografía gastronómica: el plato, la cocina y la sala, con una luz y unos encuadres pensados para abrir el apetito. Hacemos las sesiones en tu restaurante u hotel: platos, habitaciones, equipo, ambiente y clientes. Pensamos cada sesión para que sirva en redes, en la web, en Google y en los anuncios, en formato vertical y horizontal.</p>"},
        {"title": "Gestión de redes sociales", "id": "redes",
         "list": ["Estrategia y calendario mensual alineados con tu temporada.",
                  "Publicaciones, reels y stories con textos en castellano, catalán o inglés.",
                  "Respuesta a comentarios y mensajes en el horario acordado.",
                  "Informe mensual con lo que ha funcionado y lo que cambiamos."]},
        {"title": "Influencers y prensa", "id": "influencers", "image": ("capitan-hook-amigas-aperol", "Amigas con Aperol en la terraza de Capitan Hook, colaboración con creadoras de contenido"),
         "html": "<p>Seleccionamos creadores con público real en Mallorca y en tus mercados, organizamos la visita y medimos el resultado. Como periodistas, también preparamos notas de prensa y contactos con medios locales, de viajes y de gastronomía.</p>"},
    ],
    "prices_title": "Precios de redes sociales y contenido",
    "prices": [("Gestión de redes sociales", P_REDES, "al mes, una red social con calendario, publicaciones y stories"),
               ("Sesión de foto o vídeo", P_SESION, "por sesión en tu negocio, con edición incluida"),
               ("Campaña con influencers y prensa", P_INFLUENCERS, "por campaña, según número de perfiles y alcance")],
    "prices_note": "Precios orientativos sin IVA. Te enviamos un presupuesto cerrado tras la primera llamada.",
    "cases_title": "Proyectos de contenido y redes",
    "cases": ["izakaya", "capitan-hook", "yaa-yogurt"],
    "related": [
        {"title": "Restaurantes", "href": "/restaurantes/", "text": "Redes y contenido pensados para llenar mesas."},
        {"title": "Hoteles y agroturismos", "href": "/hoteles-y-agroturismos/", "text": "Contenido que transmite la experiencia y genera reservas."},
        {"title": "Publicidad online", "href": "/publicidad-online/", "text": "Llevamos tu mejor contenido a más gente con Meta Ads."},
    ],
    "faqs": [
        ("¿Cuánto cuesta la gestión de redes sociales de un restaurante en Mallorca?",
         f"Con nosotros empieza en {P_REDES} € al mes por una red social, con estrategia, calendario, publicaciones, stories e informe mensual. El precio final depende del número de redes y de publicaciones."),
        ("¿Las fotos y los vídeos están incluidos en la gestión de redes?",
         "Las sesiones se presupuestan aparte o se incluyen en un plan mensual, según lo que necesites."),
        ("¿Qué redes sociales gestionáis?",
         "Sobre todo Instagram y TikTok, que es donde se decide a dónde ir a comer o dónde alojarse. También Facebook cuando tiene sentido para tu público."),
        ("¿Cómo elegís a los influencers?",
         "Por su público real, no por su número de seguidores: dónde vive su audiencia, cómo interactúa y si encaja con tu negocio. Después medimos visitas, reservas y alcance."),
        ("¿Podéis ayudarme a salir en prensa?",
         "Sí. Mar Fàbregas es periodista y preparamos notas de prensa y contactos con medios cuando hay algo que contar, como una apertura, un nuevo chef o una temporada."),
    ],
},
{
    "path": "/publicidad-online/", "crumb": "Publicidad online", "eyebrow": "Servicio", "is_service": True,
    "title": "Meta Ads y Google Ads para restaurantes y hoteles | Maar Studio Creativo",
    "description": f"Campañas en Meta Ads y Google Ads para restaurantes, hoteles y agroturismos de Mallorca. Gestión desde {P_ADS} €/mes más inversión.",
    "h1": "Publicidad online para restaurantes y hoteles en Mallorca: Meta Ads y Google Ads",
    "service_type": "Gestión de publicidad en Meta Ads y Google Ads",
    "og": "kno-ma-sakes", "hero": "kno-ma-sakes", "hero_alt": "Selección de sakes japoneses en la barra de Kno-ma, Mallorca",
    "answer": (f"Como agencia de marketing para restaurantes y hoteles en Mallorca, gestionamos campañas en Meta Ads (Instagram y Facebook) y Google Ads para que restaurantes, hoteles y agroturismos de Mallorca "
               f"consigan reservas, llamadas y visitas. La gestión empieza en {P_ADS} € al mes, más la inversión en anuncios."),
    "sections": [
        {"title": "Meta Ads: Instagram y Facebook", "id": "meta-ads", "image": ("capitan-hook-coche-clasico", "Clientes llegando en un coche clásico a Capitan Hook, Mallorca"),
         "html": "<p>Con Meta Ads llevamos tu mejor contenido a quien todavía no te conoce: turistas que ya están en la isla o que planean su viaje, y residentes de tu zona. Ideal para aperturas, temporadas, eventos y menús especiales.</p>"},
        {"title": "Google Ads", "id": "google-ads",
         "html": "<p>Con Google Ads apareces cuando alguien busca activamente: «restaurante en Palma», «hotel boutique en Sóller», «agroturismo con piscina en Mallorca». Es la forma más directa de captar reservas en tu web.</p>"},
        {"title": "Cómo trabajamos las campañas", "id": "metodo",
         "list": ["Definimos el objetivo: reservas, llamadas, visitas o seguidores.",
                  "Creamos los anuncios con contenido propio, no con fotos de banco.",
                  "Medimos conversiones en tu web y en tu sistema de reservas cuando es posible.",
                  "Informe mensual claro y ajustes continuos del presupuesto."]},
    ],
    "prices_title": "Precios de publicidad online",
    "prices": [("Gestión de Meta Ads", P_ADS, "al mes, más la inversión en anuncios"),
               ("Gestión de Google Ads", P_ADS, "al mes, más la inversión en anuncios")],
    "prices_note": "Precios orientativos sin IVA. La inversión en anuncios la pagas directamente a Meta o a Google, y te recomendamos el presupuesto según tus objetivos.",
    "cases_title": "Proyectos con campañas de Meta Ads",
    "cases": ["mallorca-restaurant-week", "capitan-hook", "burc"],
    "related": [
        {"title": "Restaurantes", "href": "/restaurantes/", "text": "Campañas para llenar mesas, también en temporada baja."},
        {"title": "Hoteles y agroturismos", "href": "/hoteles-y-agroturismos/", "text": "Campañas para conseguir reservas directas."},
        {"title": "Redes sociales y contenido", "href": "/redes-sociales-contenido-influencers/", "text": "El contenido que hace que tus anuncios funcionen."},
    ],
    "faqs": [
        ("¿Qué es mejor para un restaurante, Meta Ads o Google Ads?",
         "Depende del objetivo. Meta Ads funciona para despertar el interés de quien aún no te conoce; Google Ads, para captar a quien ya está buscando dónde comer o dormir. Muchas veces la mejor opción es combinarlos."),
        ("¿Cuánto hay que invertir en anuncios?",
         "Te recomendamos un presupuesto según tus objetivos y tu temporada. La inversión se paga directamente a Meta o a Google, aparte de nuestra gestión."),
        ("¿Cuánto cuesta la gestión de campañas?",
         f"Desde {P_ADS} € al mes por plataforma, más la inversión en anuncios."),
        ("¿Podéis medir cuántas reservas llegan de los anuncios?",
         "Sí, cuando tu web o tu sistema de reservas lo permite. Si no, medimos llamadas, clics para reservar y visitas."),
    ],
},
{
    "path": "/seo-local/", "crumb": "SEO local", "eyebrow": "Servicio", "is_service": True,
    "title": "SEO local para restaurantes y hoteles en Mallorca | Maar Studio Creativo",
    "description": "Aparece en Google Maps y en las respuestas de la IA cuando buscan dónde comer o dormir en Mallorca. Ficha de Google, reseñas, web y contenido.",
    "h1": "SEO local para restaurantes y hoteles en Mallorca",
    "service_type": "SEO local y posicionamiento en Google",
    "og": "kno-ma-plato-autor", "hero": "kno-ma-plato-autor", "hero_alt": "Plato de autor sobre fondo blanco, fotografía gastronómica en Mallorca",
    "answer": (f"Como agencia de marketing para restaurantes y hoteles en Mallorca, hacemos que tu restaurante, hotel o agroturismo aparezca en Google Maps, en las búsquedas locales y en las respuestas de herramientas de inteligencia artificial como ChatGPT o Gemini. "
               f"El SEO local empieza en {P_SEO_MES} €, tanto la puesta a punto de tu ficha de Google como el servicio mensual."),
    "sections": [
        {"title": "Por qué importa el SEO local", "id": "por-que",
         "html": "<p>Cuando alguien busca «restaurante cerca», «dónde cenar en Palma» o «agroturismo en Mallorca», Google enseña primero el mapa con tres negocios. Y cada vez más gente pregunta directamente a la inteligencia artificial. Si tu ficha y tu web no están cuidadas, la reserva se la lleva otro.</p>"},
        {"title": "Qué incluye", "id": "incluye",
         "list": ["Puesta a punto de tu ficha de Google: categorías, horarios, fotos, carta, enlaces de reserva y publicaciones.",
                  "Estrategia para conseguir más reseñas y responderlas bien.",
                  "Revisión de tu web: velocidad, textos, datos estructurados y páginas por servicio o zona.",
                  "Presencia coherente en directorios, guías y medios locales.",
                  "Contenido pensado para que la inteligencia artificial te entienda y te cite.",
                  "Informe mensual de posiciones, llamadas y visitas desde Google."]},
        {"title": "SEO para la era de la inteligencia artificial", "id": "ia",
         "html": "<p>Herramientas como ChatGPT, Perplexity o Gemini recomiendan restaurantes y hoteles a partir de lo que encuentran en la web: tu ficha de Google, tus reseñas, tu web y lo que dicen de ti los medios. Trabajamos todas esas piezas a la vez para que tu negocio sea una respuesta clara y fiable.</p>"},
    ],
    "prices_title": "Precios de SEO local",
    "prices": [("Puesta a punto de la ficha de Google", P_SEO_PUESTA, "pago único"),
               ("SEO local mensual", P_SEO_MES, "al mes, con informe mensual")],
    "prices_note": "Precios orientativos sin IVA. Te enviamos un presupuesto cerrado tras revisar tu ficha y tu web.",
    "related": [
        {"title": "Restaurantes", "href": "/restaurantes/", "text": "SEO local para que te encuentren cuando buscan dónde comer."},
        {"title": "Hoteles y agroturismos", "href": "/hoteles-y-agroturismos/", "text": "SEO para aparecer cuando buscan dónde alojarse en tu zona."},
        {"title": "Redes sociales y contenido", "href": "/redes-sociales-contenido-influencers/", "text": "Fotos propias que también mejoran tu ficha de Google."},
    ],
    "faqs": [
        ("¿Qué es el SEO local?",
         "Es el trabajo para que un negocio aparezca en Google Maps y en los resultados de búsqueda de su zona: ficha de Google, reseñas, web y presencia en otros sitios de internet."),
        ("¿Cuánto tarda en notarse el SEO local?",
         "La puesta a punto de la ficha de Google suele notarse en pocas semanas. El trabajo de web, reseñas y menciones se acumula durante varios meses."),
        ("¿Cómo consigo que ChatGPT o Google recomienden mi restaurante?",
         "Con información clara y coherente en tu web y en tu ficha de Google, buenas reseñas y menciones en medios y guías. Esas son las fuentes que usan las herramientas de inteligencia artificial."),
        ("¿Cuánto cuesta el SEO local?",
         f"Empieza en {P_SEO_MES} €, tanto la puesta a punto de la ficha de Google (pago único) como el SEO local mensual."),
        ("¿Necesito una web nueva para hacer SEO local?",
         "No siempre. Revisamos la que tienes y te decimos qué mejorar. Si hace falta, proponemos cambios concretos."),
    ],
},
]

CONTACT = {
    "title": "Contacto | Maar Studio Creativo, marketing en Mallorca",
    "description": "Cuéntanos tu proyecto o agenda una llamada con Maar Studio Creativo, agencia de marketing para restaurantes y hoteles en Mallorca.",
    "h1": "Hablemos de tu restaurante u hotel",
    "lead": "Cuéntanos qué necesitas y te respondemos en uno o dos días laborables. Si lo prefieres, escríbenos directamente por WhatsApp.",
    "types": ["Restaurante", "Hotel", "Agroturismo", "Otro"],
    "booking_text": "Escríbenos por WhatsApp y buscamos un momento para una primera llamada de unos 20 minutos, sin compromiso, para conocer tu negocio y ver si encajamos.",
}

BLOG = {
    "title": "Blog de marketing para restaurantes y hoteles | Maar Studio Creativo",
    "description": "Guías y consejos de marketing para restaurantes, hoteles y agroturismos de Mallorca: redes, Google, publicidad y prensa.",
    "h1": "Blog de marketing para restaurantes y hoteles",
    "lead": "Guías prácticas para restaurantes, hoteles y agroturismos de Mallorca, escritas desde la experiencia del día a día.",
    "categories": [("Restaurantes", "cómo llenar mesas todo el año"), ("Hoteles y agroturismos", "reservas directas y temporada media"),
                   ("Redes y contenido", "Instagram, TikTok, fotos y vídeos"), ("Google y SEO local", "ficha de Google, reseñas e inteligencia artificial"),
                   ("Publicidad", "Meta Ads y Google Ads")],
    "posts": [{'path': '/blog/restaurantes-google-maps-mallorca/', 'file': 'restaurantes-google-maps-mallorca', 'date': '2027-01-02', 'category': 'Restaurantes', 'title': 'Cómo aparecer en Google Maps: restaurantes en Mallorca', 'description': 'Las redes no bastan: qué tener al día en Google, la web, la carta y las reseñas para que encuentren tu restaurante en Mallorca.', 'h1': 'Cómo aparecer en Google Maps con tu restaurante en Mallorca (y por qué no basta con las redes)', 'cover': 'burc-mallorca-mesa', 'cover_alt': 'Mesa de Burc en Mallorca con varios platos para compartir', 'faqs': [('¿Basta con tener Instagram para atraer clientes a un restaurante?', 'Ayuda a que te descubran, pero muchos clientes consultan Google antes de reservar. Si la ficha o la carta no están al día, parte del trabajo hecho en redes se pierde.'), ('¿Por qué mi restaurante no aparece en Google Maps?', 'Lo primero es comprobar que la ficha esté verificada. Si lo está, las causas habituales son que falten datos, que la categoría sea demasiado general o que la persona que busca esté lejos.'), ('¿Cuánto tarda en notarse?', 'Los cambios en la ficha suelen notarse en unas semanas. Las reseñas, la web y los enlaces necesitan varios meses.')]},
              {"path": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "file": "como-elegir-agencia-marketing", "date": "2026-12-08",
               "category": "Restaurantes y hoteles", "title": "Cómo elegir agencia de marketing para restaurantes y hoteles en Mallorca",
               "description": "Qué mirar y qué preguntar antes de contratar una agencia de marketing para tu restaurante, hotel o agroturismo en Mallorca, con preguntas para la primera reunión.",
               "h1": "Cómo elegir agencia de marketing para restaurantes y hoteles en Mallorca",
               "cover": "maar-studio-oficina", "cover_alt": "Moodboard y planificación de contenido en el estudio de Maar Studio Creativo",
               "faqs": [("¿Cuánto cuesta una agencia de marketing para un restaurante en Mallorca?", f"Depende de los servicios. Como referencia, en Maar Studio Creativo la gestión de redes empieza en {P_REDES} € al mes y la de Meta Ads o Google Ads en {P_ADS} € al mes, más la inversión en anuncios. Pide siempre un presupuesto cerrado y por escrito."),
                        ("¿Es mejor una agencia especializada en hostelería o una generalista?", "Para un restaurante o un hotel, una especializada suele entender antes el negocio: cómo se decide una reserva, el peso de las reseñas y las OTA y el ritmo de las temporadas. Lo importante es que lo demuestre con trabajos reales."),
                        ("¿Qué debe incluir el marketing de un restaurante o un hotel?", "Como mínimo, contenido propio, redes sociales, una ficha de Google cuidada y una web clara. Según el negocio, también publicidad online, newsletters, influencers y prensa.")]},
              {'path': '/blog/hoteles-mallorca-temporada-baja/', 'file': 'hoteles-mallorca-temporada-baja', 'date': '2026-12-07', 'category': 'Hoteles y agroturismos', 'title': 'Hoteles en Mallorca en temporada baja: cómo llenar habitaciones | Maar Studio', 'description': 'Guía de una agencia de marketing especializada en hoteles en Mallorca: cómo llenar tu hotel o agroturismo en temporada baja y conseguir más reservas directas.', 'h1': 'Cómo llenar tu hotel o agroturismo en Mallorca en temporada baja (y conseguir más reservas directas)', 'cover': 'calo-des-moro-mallorca', 'cover_alt': 'Caló des Moro, una cala entre acantilados en Santanyí, Mallorca', 'faqs': [('¿Cómo aumentar la ocupación de un hotel en temporada baja?', 'Dando al viajero un motivo concreto para venir fuera del verano, creando paquetes con experiencias en lugar de bajar precios y comunicándolo con dos o tres meses de antelación en redes, newsletter y anuncios.'), ('¿Cómo conseguir más reservas directas sin depender de Booking?', 'Con una web rápida y un motor de reservas sencillo, una ventaja clara por reservar directo, una ficha de Google cuidada y una newsletter a antiguos huéspedes, que suele ser el canal directo más rentable.'), ('¿Por qué contratar una agencia especializada en hoteles en Mallorca?', 'Porque sabe cómo se decide una estancia en la isla, qué mercados viajan en cada temporada y qué motivos funcionan en invierno, y conecta contenido, redes, SEO y publicidad para conseguir reservas directas.')]}],
}

LLMS_INTRO = ("Maar Studio Creativo es una agencia de marketing para restaurantes y hoteles en Mallorca (Illes Balears, España), fundada por la periodista "
              "Mar Fàbregas. Trabaja con restaurantes, hoteles, agroturismos y eventos. "
              "Trabaja con un número limitado de proyectos y reúne en una sola agencia contenido, redes sociales, "
              "Meta Ads, Google Ads, SEO local, influencers y prensa.")

LLMS_FACTS = [
    "Zona de trabajo: toda Mallorca.",
    "Idiomas: castellano, catalán e inglés, y otros idiomas con traductores profesionales.",
    "Fundadora: Mar Fàbregas, periodista. Antes de fundar la agencia trabajó en los departamentos de marketing de hoteles de lujo, como St. Regis Mardavall Mallorca Resort, y para marcas como Puro Group, y en comunicación para restaurantes de referencia de Mallorca, algunos con estrella Michelin.",
    f"Precios orientativos: gestión de redes sociales desde {P_REDES} €/mes; creación de contenido desde {P_SESION} €; influencers y prensa desde {P_INFLUENCERS} € por campaña; Meta Ads o Google Ads desde {P_ADS} €/mes de gestión más inversión; SEO local desde {P_SEO_MES} €/mes.",
    "Proyectos destacados: Mallorca Restaurant Week, Kno-ma (la única barra omakase de Mallorca), Izakaya (Palma), Capitan Hook, Yaa Yogurt, Burc y The Battle of Stars.",
    "Contacto: marfabregas@maarstudiocreativo.com · +34 608 46 38 78 · https://maarstudiocreativo.com/contacto/",
]


# ---------------- Páginas de proyecto: reto y estrategia ----------------
# Solo hechos confirmados. Sin cifras ni resultados.
CASE_STORY = {
    "mallorca-restaurant-week": {
        "challenge": "Mallorca Restaurant Week reúne en una misma edición a algunos de los restaurantes más destacados de la isla. El reto de 2026 era doble: dar a conocer el evento en su conjunto y, a la vez, que cada restaurante participante tuviera su propio protagonismo ante su público.",
        "approach": "Planteamos una estrategia de redes sociales que presentara el evento como un todo y diera espacio a cada restaurante, con su cocina y su sala. La apoyamos con campañas de Meta Ads planificadas para llevar esa comunicación más allá de quienes ya seguían el evento.",
        "did": ["Estrategia de redes sociales para la edición de 2026", "Gestión de las redes del evento", "Planificación y gestión de campañas en Meta Ads"],
    },
    "kno-ma": {
        "challenge": "Una barra omakase es una experiencia difícil de explicar en una pantalla: pocos asientos, el chef delante y un menú que se descubre pieza a pieza. Kno-ma es la única de Mallorca, y el reto era transmitir esa precisión y esa intimidad a quien todavía no la conoce.",
        "approach": "Construimos el contenido alrededor del detalle: el producto, el chef trabajando en la barra y cada pieza contada como un momento único. Una mirada sobria y cuidada, coherente con la experiencia que se vive dentro.",
        "did": ["Gestión de redes sociales", "Creación de contenido"],
    },
    "izakaya": {
        "challenge": "Que quien todavía no ha estado en Izakaya entienda, antes de reservar, qué va a vivir: no solo qué se come, sino el ambiente, el ritmo y el carácter de un restaurante de alta cocina japonesa en Palma.",
        "approach": "Creamos un universo de contenido con una mirada cuidada y sensorial: platos como el tataki de atún o el sashimi, los cócteles de la barra, el comedor y las personas que cenan en él. Un lenguaje visual que cuenta la personalidad del restaurante antes del primer bocado.",
        "did": ["Creación de contenido de foto y vídeo para redes sociales"],
    },
    "capitan-hook": {
        "challenge": "Un restaurante frente al mar con dos públicos muy distintos: el turista que está de vacaciones y el cliente local. Había que construir una presencia digital sólida y llegar a los dos durante la temporada.",
        "approach": "Desarrollamos una estrategia de redes con contenido propio centrado en lo que hace único a Capitan Hook: la terraza junto al mar, los platos y el ambiente con amigos. Las campañas de Meta Ads llevaron ese contenido a más gente a lo largo de la temporada.",
        "did": ["Estrategia de redes sociales", "Gestión de redes", "Creación de contenido", "Campañas de Meta Ads durante la temporada"],
    },
    "burc": {
        "challenge": "Un trabajo concentrado en la temporada de verano, cuando la competencia por la atención es mayor. El reto era ganar visibilidad desde el principio y mantener una presencia constante durante esos meses.",
        "approach": "Creamos contenido propio con lo que mejor define a Burc y lo llevamos a más gente con campañas de Meta Ads. Además, mantuvimos al día sus fotos y su ficha de Google y respondimos a las reseñas, para reforzar su presencia digital.",
        "did": ["Gestión de redes sociales durante la temporada de verano", "Creación de contenido", "Campañas de Meta Ads", "Actualización de fotos y de la ficha de Google", "Respuesta a reseñas"],
    },
    "the-battle-of-stars": {
        "challenge": "Un torneo de golf solidario con caras muy conocidas del deporte, como Rafa Nadal o Luis Milla, y una causa detrás: la lucha contra la ELA y la esclerosis múltiple. El reto era que lo que pasaba en el campo llegara mucho más lejos y que la causa ganara visibilidad.",
        "approach": "Planteamos la comunicación en tres momentos: antes del torneo, durante y después. Creamos una narrativa de contenido que capturó la energía del evento y de sus protagonistas, y la trasladamos a redes para dar más visibilidad a la causa.",
        "did": ["Comunicación digital antes, durante y después del torneo", "Creación de contenido", "Gestión de redes sociales"],
    },
}
for _k, _v in CASE_STORY.items():
    CASES[_k].update(_v)


# ---------------- Página «Sobre Mar» ----------------
ABOUT_PAGE = {
 "title": "Mar Fàbregas, periodista y fundadora de Maar Studio Creativo",
 "description": "Mar Fàbregas es periodista y fundadora de Maar Studio Creativo, agencia de marketing para restaurantes y hoteles en Mallorca. Antes trabajó en marketing de hoteles de lujo como St. Regis Mardavall.",
 "h1": "Mar Fàbregas",
 "crumb": "Sobre Mar",
 "eyebrow": "Sobre Mar",
 "lead": "Periodista y fundadora de Maar Studio Creativo, una agencia de marketing para restaurantes y hoteles en Mallorca.",
 "sections": [
  [
   "De dónde vengo",
   "<p>Antes de fundar la agencia trabajé en los departamentos de marketing de hoteles de lujo, como St. Regis Mardavall Mallorca Resort, y para marcas como Puro Group. Así que conozco el sector desde dentro: cómo se decide, cómo se reserva y qué necesita cada temporada.</p>"
  ],
  [
   "Mirada de periodista",
   "<p>Soy periodista de formación, y eso se nota en cómo trabajo. Busco la historia de cada restaurante y de cada hotel, y la cuento bien, en el canal adecuado y en el idioma de cada cliente.</p>"
  ],
  [
   "Maar Studio Creativo",
   "<p>Maar Studio Creativo es una agencia de marketing para restaurantes y hoteles en Mallorca. Llevamos las redes sociales, creamos contenido propio de foto y vídeo, gestionamos campañas en Meta Ads, newsletters y SEO local para restaurantes, hoteles y agroturismos de la isla. Hemos trabajado con <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a>, <a href=\"/proyectos/burc/\">Burc</a> y <a href=\"/proyectos/the-battle-of-stars/\">The Battle of Stars</a>.</p><p>Somos tu equipo de marketing externalizado: estrategia, contenido y resultados, desde Mallorca.</p>"
  ]
 ]
}
