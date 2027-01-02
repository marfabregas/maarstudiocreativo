# -*- coding: utf-8 -*-
"""Website copy in British English. Links keep the Spanish paths: the build turns them into /en/ paths."""
from contenido import (P_REDES, P_SESION, P_INFLUENCERS, P_ADS, P_SEO_MES, P_SEO_PUESTA, LEGAL)  # noqa: F401
import contenido as _es

SITE = dict(_es.SITE, whatsapp="https://wa.me/34608463878?text=Hello%2C%20I%27d%20like%20to%20talk%20to%20Maar%20Studio%20Creativo%20about%20my%20project")

NAV_SERVICES = [
    ("/redes-sociales-contenido-influencers/#redes", "Social media management"),
    ("/redes-sociales-contenido-influencers/#contenido", "Content creation"),
    ("/publicidad-online/", "Meta Ads and Google Ads"),
    ("/seo-local/", "SEO"),
]

CTA = {
    "title": "Let's work together",
    "text": "We work with a limited number of projects so that each one gets the time it deserves.",
}

ABOUT = {
    "title": "A journalist behind every project",
    "html": ("<p>Maar Studio Creativo was founded by Mar Fàbregas, a journalist by training. Before setting up the studio, "
             "she worked in the marketing departments of luxury hotels such as St. Regis Mardavall Mallorca Resort, and for brands such as Puro Group. "
             "She knows the industry inside out: how guests decide, how they book and what each season needs.</p>"
             "<p>That journalist's eye is at the heart of everything we do: finding the story behind each business and telling it well, "
             "on the right channel and in each guest's language. That is why we keep our client list small "
             "and get involved in everything a project needs, from the moment someone first discovers the restaurant or hotel to the day they book and come back.</p>"),
    "schema": "Journalist and founder of Maar Studio Creativo, a marketing agency for restaurants and hotels in Mallorca. She previously worked in the marketing departments of luxury hotels such as St. Regis Mardavall Mallorca Resort, and for brands such as Puro Group.",
}

CASES = {
    "mallorca-restaurant-week": {
        "name": "Mallorca Restaurant Week", "tag": "Restaurants · The best of Mallorca's restaurants",
        "tagline": "One of the island's biggest food events, bringing together a hand-picked selection of Mallorca's best restaurants.",
        "text": "For the 2026 edition we handled the event's entire digital presence, from the social media strategy to planning and running the Meta Ads campaigns, extending its reach and connecting each participating restaurant with its audience.",
        "services": "social media strategy, social media management and Meta Ads",
        "photos": [("mallorca-restaurant-week-vieira", "Plated scallop at a Mallorca Restaurant Week restaurant"),
                   ("mallorca-restaurant-week-plato", "Raw fish dish with yellow sauce at Mallorca Restaurant Week"),
                   ("mallorca-restaurant-week-restaurante", "Interior of a restaurant taking part in Mallorca Restaurant Week 2026")],
    },
    "kno-ma": {
        "name": "Kno-ma", "tag": "Restaurants · Omakase counter",
        "tagline": "The only omakase counter in Mallorca.",
        "text": "We manage Kno-ma's social media and create its content, in a style that captures the precision and intimacy of omakase: a handful of seats, the chef right in front of you and every piece served as a moment of its own.",
        "services": "social media management and content creation",
        "photos": [("kno-ma-nigiri-caviar", "Tuna nigiri with caviar at Kno-ma, omakase counter in Mallorca"),
                   ("kno-ma-barra-omakase", "Chef at the Kno-ma omakase counter in Mallorca"),
                   ("kno-ma-atun-toro", "Close-up of toro tuna at Kno-ma, omakase in Mallorca"),
                   ("kno-ma-nigiri", "Nigiri served on stone at Kno-ma")],
    },
    "izakaya": {
        "name": "Izakaya", "tag": "Restaurants · Japanese fine dining in Palma",
        "tagline": "Japanese fine dining in the heart of Palma.",
        "text": "We built a body of content that captures the Izakaya experience with a careful, sensory eye: not just the dishes, but the character, rhythm and personality of the restaurant before the first bite.",
        "services": "photo and video content creation for social media",
        "photos": [("izakaya-palma-cena", "Guest dining at Izakaya restaurant in Palma"),
                   ("izakaya-palma-tataki-atun", "Tuna tataki at Izakaya, Japanese restaurant in Palma"),
                   ("izakaya-palma-restaurante", "Dining room at Izakaya Japanese restaurant in Palma"),
                   ("izakaya-palma-coctel", "Signature cocktail at the bar of Izakaya Palma")],
    },
    "capitan-hook": {
        "name": "Capitan Hook", "tag": "Restaurants · Seafront",
        "tagline": "Good food, with the sea as the backdrop.",
        "text": "We developed the social media strategy, created the content and ran Meta Ads campaigns throughout the season, building a strong online presence that reaches visitors and locals alike.",
        "services": "social media strategy and management, content creation and Meta Ads",
        "photos": [("capitan-hook-ensalada", "Salad and a glass of white wine at Capitan Hook, Mallorca"),
                   ("capitan-hook-aperol-terraza", "Friends toasting with Aperol on the terrace at Capitan Hook, Mallorca"),
                   ("capitan-hook-wrap", "Freshly served wrap at Capitan Hook"),
                   ("capitan-hook-terraza-mar", "Guest in a straw hat having lunch on Capitan Hook's seafront terrace")],
    },
    "burc": {
        "name": "Burc", "tag": "Restaurants · Summer season",
        "tagline": "Where food and summer meet.",
        "text": "We managed its social media throughout the summer season, with original content and Meta Ads campaigns to extend its reach and strengthen its digital presence.",
        "services": "social media management, content creation and Meta Ads",
        "photos": [("burc-mallorca-nachos", "Guest tasting nachos at Burc"),
                   ("burc-mallorca-alitas", "Guest biting into chicken wings at Burc, Mallorca"),
                   ("burc-mallorca-mesa", "Sharing table with wings, nachos and gyozas at Burc"),
                   ("burc-mallorca-bocadillo", "Sandwich with crispy onions and a cocktail at Burc")],
    },
    "yaa-yogurt": {
        "name": "Yaa Yogurt", "tag": "Restaurants · Frozen yogurt",
        "tagline": "Colour, fruit and summer in every cup.",
        "text": "We created the photography for its website and menu: product, colour and summer moments by the sea, with images designed to make you hungry at first glance.",
        "services": "content creation for the website and menu",
        "photos": [("yaa-yogurt-copas", "Two Yaa Yogurt frozen yogurt cups with fruit and marshmallows"),
                   ("yaa-yogurt-frozen", "Young woman eating Yaa Yogurt frozen yogurt"),
                   ("yaa-yogurt-amigas-mar", "Friends with Yaa Yogurt smoothies on the rocks by the sea in Mallorca"),
                   ("yaa-yogurt-cucurucho", "Girl with a Yaa Yogurt cone")],
    },
    "the-battle-of-stars": {
        "name": "The Battle of Stars", "tag": "Sports event · Charity golf",
        "tagline": "When sport comes together for something bigger.",
        "text": "We developed and managed the digital communication before, during and after the tournament, with content that brought the energy of the day to social media and raised awareness of the fight against ALS and multiple sclerosis.",
        "services": "digital communication, content creation and social media management",
        "photos": [("the-battle-of-stars-rafa-nadal", "Rafa Nadal on the green at The Battle of Stars in Mallorca"),
                   ("the-battle-of-stars-luis-milla", "Luis Milla at The Battle of Stars charity golf tournament"),
                   ("the-battle-of-stars-golf-equipo", "Abdón and other players celebrating on the green at The Battle of Stars"),
                   ("the-battle-of-stars-campo-son-servera", "Golf buggy at Son Servera golf course during The Battle of Stars")],
    },
}

PROJECTS = {
    "title": "Restaurant and hotel marketing projects in Mallorca | Maar Studio Creativo",
    "description": "Content, social media and Meta Ads projects by Maar Studio Creativo for restaurants, events and brands in Mallorca.",
    "h1": "Projects",
    "lead": "Some of the restaurants, events and brands we have worked with in Mallorca. Every project has its own story and its own goal.",
    "order": _es.PROJECTS["order"],
}

HOME = {
    "title": "Marketing agency for restaurants and hotels in Mallorca | Maar Studio Creativo",
    "description": "Marketing agency for restaurants and hotels in Mallorca. Content, social media, Meta Ads, Google Ads, local SEO and influencers, led by a journalist.",
    "slogan": "Marketing agency for restaurants and hotels in Mallorca",
    "h1_html": "Marketing agency for restaurants and hotels in Mallorca",
    "poster": "mallorca-restaurant-week-palma-catedral",
    "poster_alt": "Woman with a glass of wine facing Palma Cathedral, Mallorca",
    "answer": ("<strong>Maar Studio Creativo</strong> is a marketing agency for restaurants and hotels in Mallorca. "
               "We work with restaurants, hotels and agroturismos: content, social media, Meta Ads, Google Ads and SEO "
               "that make guests choose you before they arrive."),
    "services": [
        {"title": "Social media management", "href": "/redes-sociales-contenido-influencers/#redes",
         "text": "Strategy, calendar, posts and stories on Instagram and TikTok, with a monthly report.",
         "items": ["Annual or seasonal strategy", "Content calendar", "Posts, reels and stories", "Community management", "Monthly report"], "image": ("capitan-hook-aperol-terraza", "Friends toasting with Aperol on the terrace at Capitan Hook, Mallorca")},
        {"title": "Content creation", "href": "/redes-sociales-contenido-influencers/#contenido",
         "text": "Photographers and videographers for every project. Social media, web and ads for your hotel or restaurant in Mallorca.",
         "items": ["Creative direction", "Photography and video for your business", "Reels and trending formats", "Influencers and press"], "image": ("kno-ma-nigiri-caviar", "Tuna nigiri with caviar at Kno-ma, omakase counter in Mallorca")},
        {"title": "Meta Ads and Google Ads", "href": "/publicidad-online/",
         "text": "Campaigns focused on bookings, calls and visits.",
         "items": ["Meta Ads: Instagram and Facebook", "Google Ads", "Ads made with your own content", "Booking tracking"], "image": ("burc-mallorca-mesa", "Sharing table with wings, nachos and gyozas at Burc")},
        {"title": "SEO", "href": "/seo-local/",
         "text": "Google Business Profile, reviews, website and content so you show up on Google Maps and in AI answers.",
         "items": ["An up-to-date Google profile", "Review strategy", "Website and structured data", "Visibility in AI"], "image": ("mallorca-restaurant-week-palma-catedral", "Terrace overlooking Palma Cathedral, local SEO in Mallorca")},
    ],
    "why": [
        ("We are from Mallorca.", "We know the island, its culture and its seasons."),
        ("A journalist's eye.", "We find the story behind your business and tell it properly."),
        ("Experience in the sector.", "We have worked with luxury hotels and some of the island's best restaurants, Michelin-starred ones included."),
        ("Everything you need.", "Content, social media, advertising and local SEO, all joined up, with one point of contact."),
        ("A limited client list.", "We work with a limited number of projects so that each one gets the time it deserves."),
        ("In your guests' language.", "Spanish, Catalan and English, plus professional translators for German, French and other markets."),
    ],
    "steps_title": "A clear process, from start to finish",
    "steps_lead": "Every project starts with understanding your business, not with posting.",
    "steps": [
        ("Getting to know you", "A first call to understand your business, your guests and your annual or seasonal goals."),
        ("Strategy", "We define messages, channels, calendar and budget, with measurable goals."),
        ("Production", "Shoots with our photographers and videographers, copy, campaigns and work with creators or the press."),
        ("Measure and adjust", "Clear monthly reports, and changes based on what the results tell us."),
    ],
    "why_text": "We're from here, and it shows. We live in Mallorca all year round, we know its culture and its pace, and we tell each business's story with a tailor-made strategy.",
    "social_tabs": [
        ("Strategy and community", "An annual or seasonal strategy so you know what to say and when, with posts, stories and community management in your brand's voice.", "instagram-maar-studio", "Maar Studio Creativo's Instagram profile"),
        ("Photography", "Shoots at your restaurant or hotel: dishes, spaces, team and guests, with an editorial eye.", "capitan-hook-postre", "Biscuit dessert served at Capitan Hook, Mallorca"),
        ("Video and reels", "Reels and trending formats that capture the pace and feel of your business before guests arrive.", "video:reels-maar-studio", "Reel filmed by Maar Studio Creativo for a restaurant in Mallorca"),
    ],
    "services_heading": ("An agency", "that is part of your team."),
    "hero_bg_services": ("izakaya-palma-lamparas", "Paper lanterns in the dining room at Izakaya Palma"),
    "steps_images": [("maar-studio-oficina", "Moodboard and content planning at the Maar Studio Creativo studio"), ("izakaya-palma-pescado-fresco", "Fresh fish on a gold background, food photography shoot in Palma"), ("capitan-hook-amigas-brindis", "Friends toasting on the terrace at Capitan Hook, social media content")],
    "clients": _es.HOME["clients"],
    "panels": [
        ("Restaurants", "Restaurants", "Chef-led and concept restaurants that want to fill tables in high and low season.", "/restaurantes/", "restaurante-mallorca-comedor", "Dining room with bookshelves and velvet banquettes at Botánic restaurant, Mallorca"),
        ("Hotels", "Hotels with character", "Hotels that want more direct bookings and an image that conveys the essence of Mallorca and the experience they offer.", "/hoteles-y-agroturismos/", "", "Hotel in Mallorca"),
        ("Agroturismos", "The essence of Mallorca", "Rural estates that want to share the island's culture, landscape and cuisine, told by someone from here.", "/hoteles-y-agroturismos/", "", "Agroturismo in Mallorca"),
        ("Events", "All kinds of events", "Food, sports, corporate or private events, such as The Battle of Stars, told before, during and after.", "/proyectos/", "", "The Battle of Stars tournament in Mallorca"),
    ],
    "promises": [
        ("Hotels", "We make sure guests see you before they arrive.", "/hoteles-y-agroturismos/"),
        ("Restaurants", "We make sure you're chosen all year round: discovered by visitors, remembered by locals.", "/restaurantes/"),
    ],
    "social_title": "Follow us on social media",
    "social_lead": "A look at our day-to-day.",
    "about_label": "Who is behind it",
    "about_line": "We become part of your in-house team. Personal, hands-on, every day.",
    "cases_lead": "Some of the businesses we have worked with in Mallorca.",
    "cases": _es.HOME["cases"],
    "faqs": [
        ("What does Maar Studio Creativo do?",
         "We are a marketing agency for restaurants and hotels in Mallorca. We create content, manage social media, run Meta Ads and Google Ads campaigns, work on local SEO and organise influencer and press activity."),
        ("What kinds of businesses do you work with?",
         "Chef-led restaurants and restaurant groups, hotels, agroturismos and events in Mallorca."),
        ("Which areas do you cover?",
         "The whole of Mallorca. Photo and video shoots take place at your venue, and the rest of the work is coordinated in person or remotely."),
        ("Which languages do you work in?",
         "We work in Spanish, Catalan and English, and we have professional translators for German, French and any other languages your guests need."),
        ("How much does it cost to work with Maar Studio Creativo?",
         "It depends on the service. After a first call we prepare a fixed quote based on your needs."),
        ("Why do you keep a limited client list?",
         "Because we know what impersonal service feels like, and we don't like it. We would rather get to know each business properly and be genuinely involved, so every client has their own strategy and a direct relationship with us."),
    ],
}

LANDINGS = [
{
    "path": "/restaurantes/", "crumb": "Restaurants", "eyebrow": "Marketing agency for restaurants",
    "hero": "atun-rojo-restaurante-mallorca", "hero_alt": "Bluefin tuna loin on a board, food photography for restaurants in Mallorca",
    "title": "Marketing agency for restaurants in Mallorca | Maar Studio Creativo",
    "description": "Marketing agency for restaurants in Mallorca: food marketing, photography and video of your dishes, social media, Meta Ads, Google Ads and local SEO.",
    "h1": "Restaurant marketing in Mallorca",
    "service_type": "Restaurant marketing", "audience": "Restaurants",
    "answer": ("We are a marketing agency for restaurants and hotels in Mallorca. We help restaurants fill tables in high and low season with food marketing: "
               "we photograph and film their dishes, manage their social media, run Meta Ads and Google Ads campaigns and look after how they show up on Google, "
               "so they become the first choice both for visitors and for anyone looking for somewhere to eat tonight."),
    "sections": [
        {"title": "What we see every season", "id": "retos",
         "html": "<p>Restaurants in Mallorca go through a hectic summer and a long winter. Good restaurants compete with hundreds of options, visitors decide on Google Maps or Instagram in a matter of minutes, and locals need reminding, again and again, that you're still there.</p>",
         "list": ["Relying only on tourists and feeling the low season hard.",
                  "A Google profile with unanswered reviews or old photos.",
                  "No time to post regularly, or to a high standard.",
                  "Ads launched without a strategy and without tracking bookings."]},
        {"title": "Why a marketing agency that specialises in restaurants", "id": "specialists",
         "html": "<p>A restaurant isn't marketed like a shop or a clinic. You're selling an experience the customer hasn't had yet, and the decision is made in minutes, between Instagram, Google Maps and the reviews.</p><p>Our work is focused on restaurants and hotels in Mallorca. We've done it for <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a> and <a href=\"/proyectos/burc/\">Burc</a>, and before that Mar Fàbregas worked for some of the island's leading restaurants, including Michelin-starred ones.</p>"},
        {"title": "What we do for your restaurant", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Social media management", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"From €{P_REDES}/month",
              "text": "Consistent, high-quality social media that really represents your business: annual or seasonal calendar, posts, stories and a monthly report."},
             {"title": "Content creation", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"From €{P_SESION}",
              "text": "Photographers and videographers chosen for each occasion, to suit your style and the goal of each shoot: dishes, team, atmosphere and guests."},
             {"title": "Online advertising", "href": "/publicidad-online/", "price": f"From €{P_ADS}/month",
              "text": "Meta Ads and Google Ads campaigns to reach people nearby who are ready to book, including local diners in winter."},
             {"title": "Local SEO", "href": "/seo-local/", "price": f"From €{P_SEO_MES}/month",
              "text": "Ranking on Google and Google Maps: an optimised website, an up-to-date profile, reviews and content so you appear when people search for somewhere to eat in your area."},
         ]},
        {"title": "Get your restaurant recommended by AI", "id": "ia",
         "html": "<p>More and more people ask ChatGPT, Gemini or Google itself where to eat in Mallorca. These tools make recommendations based on what they find about you: your website, your Google profile, your reviews and what is published about your restaurant.</p><p>We work on all of these pieces at once, with clear, consistent information in several languages, so your restaurant is a reliable answer whenever someone asks.</p>"},
        {"title": "Influencers for your restaurant", "id": "influencers",
         "html": "<p>As journalists, we know what makes an opening, a new menu or a new chef worth talking about. We organise visits from content creators and choose profiles with a genuine audience in Mallorca, not just a large following.</p>"},
    ],
    "cases_title": "Restaurants we have worked with",
    "cases": ["mallorca-restaurant-week", "kno-ma", "izakaya", "capitan-hook", "burc", "yaa-yogurt"],
    "related": [
        {"title": "Hotels and agroturismos", "href": "/hoteles-y-agroturismos/", "text": "If your restaurant is part of a hotel or agroturismo, see how we work with places to stay."},
        {"title": "Social media and content", "href": "/redes-sociales-contenido-influencers/", "text": "How we plan a restaurant's content and social media throughout the year."},
        {"title": "Local SEO", "href": "/seo-local/", "text": "What your restaurant needs to appear on Google, Google Maps and in AI answers."},
    ],
    "faqs": [
        ("How can a restaurant in Mallorca attract more customers in the low season?",
         "By speaking to local diners too: content that shows the restaurant in winter, Meta Ads campaigns aimed at people in the area, low-season menus or events, and strong SEO so you appear when people search for somewhere to eat nearby."),
        ("How much does restaurant marketing cost in Mallorca?",
         "It depends on the service. After a first call we prepare a fixed quote based on your needs."),
        ("Which is better for a restaurant, Instagram or Google?",
         "Both, because they do different jobs. Instagram builds desire and brand; Google Maps is where the booking is decided in the moment. Ideally, the content we create works for both."),
        ("How can I get ChatGPT or Gemini to recommend my restaurant?",
         "With a clear, well-structured website, a complete Google profile, good reviews that have been answered, and mentions in the media and in guides. These are the sources AI tools rely on, and we work on them as part of our SEO service."),
        ("Why hire a marketing agency that specialises in restaurants?",
         "Because it already knows how a booking is decided, how much Google Maps and reviews matter, and how your customers change between summer and winter in Mallorca. You don't have to explain your business from scratch."),
        ("Do you take the photos and videos yourselves?",
         "Yes. We have photographers and videographers for every project and shoot at your restaurant (dishes, team, atmosphere and guests), with content designed for social media, your website, Google and ads."),
    ],
},
{
    "path": "/hoteles-y-agroturismos/", "crumb": "Hotels and agroturismos", "eyebrow": "Marketing agency for hotels",
    "title": "Marketing agency for hotels and agroturismos in Mallorca | Maar Studio Creativo",
    "description": "Marketing agency for hotels and agroturismos in Mallorca: content, social media, newsletters, Google Ads, SEO, influencers and press for more direct bookings.",
    "h1": "Marketing for hotels and agroturismos in Mallorca",
    "service_type": "Hotel marketing", "audience": "Hotels and agroturismos",
    "hero": "mar-fabregas-maar-studio-revista", "hero_alt": "Mar Fàbregas, founder of Maar Studio Creativo, looking through a magazine in the studio",
    "og": "mar-fabregas-maar-studio-revista",
    "answer": ("We are a marketing agency for restaurants and hotels in Mallorca. We help hotels and agroturismos (rural estate hotels) win more direct bookings "
               "and fill the shoulder and low-season months too, by telling the story of what makes them unique: their history, their setting and their way of life on the island. "
               "Content, social media, newsletters, Google Ads, SEO, influencers and press, backed by experience working for luxury hotels in Mallorca."),
    "sections": [
        {"title": "We know the sector from the inside", "id": "experiencia",
         "html": "<p>Before founding Maar Studio Creativo, Mar Fàbregas worked in communication and marketing for luxury hotel groups and for restaurants in Mallorca. We know how a stay is chosen, how much weight the OTAs carry and what guests expect when they are looking for somewhere with its own identity.</p><p>We speak your guests' language: Spanish, Catalan and English, and we work with professional translators for German, French and other markets.</p>"},
        {"title": "What we do for your hotel", "id": "servicios", "grid": "grid--2",
         "cards": [
             {"title": "Social media management", "href": "/redes-sociales-contenido-influencers/#redes", "price": f"From €{P_REDES}/month",
              "text": "Social media that conveys what it feels like to stay at your hotel and in Mallorca. Because it's not just a hotel: it's an experience and a destination."},
             {"title": "Content creation", "href": "/redes-sociales-contenido-influencers/#contenido", "price": f"From €{P_SESION}",
              "text": "Photography and video of rooms, food, surroundings and experiences, for social media, your website, newsletters and ads."},
             {"title": "Online advertising", "href": "/publicidad-online/", "price": f"From €{P_ADS}/month",
              "text": "Google Ads and Meta Ads campaigns to win direct bookings in the markets and months where you need them most."},
             {"title": "Local SEO", "href": "/seo-local/", "price": f"From €{P_SEO_MES}/month",
              "text": "Ranking on Google and Google Maps: an optimised website, Google profile, reviews and content so you appear when people search for somewhere to stay in your part of Mallorca."},
         ]},
        {"title": "Newsletters for guests", "id": "newsletters",
         "html": "<p>Your past guests are your best audience. We write thoughtful newsletters in their language, with seasonal news, experiences and reasons to book again directly with you, without going through an OTA. We also help new guests sign up, so they stay in touch with your hotel.</p>"},
        {"title": "Marketing for agroturismos in Mallorca", "id": "agroturismos",
         "html": "<p>More and more agroturismos are open all year round. To fill them outside the summer, you need to show what makes them special: the essence of Mallorca, its culture, the landscape, local produce, the calm, and experiences such as hiking, cycling or food.</p>",
         "list": ["Content that shows the agroturismo in every season, not just in August.",
                  "SEO for searches such as “agroturismo in Mallorca with pool” or “rural hotel in the Serra de Tramuntana”.",
                  "Campaigns in the markets that travel in spring and autumn.",
                  "Collaborations with travel and food creators and media."]},
        {"title": "Influencers and travel press", "id": "prensa",
         "html": "<p>As journalists, we prepare press releases, press trips and visits from travel content creators. We go after coverage that drives bookings, and quality mentions that also help Google and AI tools recommend your hotel.</p>"},
    ],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "If your hotel has a restaurant open to the public, we can look after it too."},
        {"title": "Hotels in the low season", "href": "/blog/hoteles-mallorca-temporada-baja/", "text": "A guide to filling your hotel or agroturismo outside the summer and getting more direct bookings."},
        {"title": "Choosing an agency", "href": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "text": "What to look for and what to ask before hiring a marketing agency for your hotel."},
    ],
    "cta_title": "Shall we get your next season ready?",
    "cta_text": "Winter is the perfect time to shoot content, tidy up your Google profile and plan your campaigns. Let's talk.",
    "faqs": [
        ("How can a hotel in Mallorca get more direct bookings?",
         "With a well-kept website and Google profile, original content that conveys the experience, newsletters to past guests, Google Ads and Meta Ads campaigns aimed at its markets, and coverage from travel media and creators. All joined up so guests book on your website rather than through an OTA."),
        ("Do you work with agroturismos?",
         "Yes. Agroturismos are one of the businesses we specialise in, especially those that open outside the summer and need to reach travellers in spring, autumn and winter."),
        ("Why hire a marketing agency that specialises in hotels?",
         "Because it knows how guests choose a stay, how much the OTAs weigh and which markets travel in each season in Mallorca, and it connects content, social media, SEO and advertising so the booking ends up on your website."),
        ("What experience do you have with hotels?",
         "Mar Fàbregas, the studio's founder, worked in communication and marketing for luxury hotel groups in Mallorca before creating Maar Studio Creativo."),
        ("Why choose a Mallorca-based agency to market my hotel?",
         "Because we are from here. We know and respect Mallorca's culture, landscape, cuisine and traditions, and we know a hotel is not just somewhere to sleep: it's the way in to the island. We tell your hotel's story from that understanding, honestly and without the clichés."),
        ("Which languages do you create hotel content in?",
         "In Spanish, Catalan and English, and with professional translators for German, French and other languages. We adapt the tone to each market."),
    ],
},
{
    "path": "/redes-sociales-contenido-influencers/", "crumb": "Social media, content and influencers", "eyebrow": "Service", "is_service": True,
    "title": "Social media and content for restaurants and hotels | Maar Studio Creativo",
    "description": f"Social media management from €{P_REDES}/month, food photography and video, and influencer and press work for restaurants and hotels in Mallorca.",
    "h1": "Social media, content and influencers for restaurants and hotels in Mallorca",
    "service_type": "Social media management, content creation and influencer marketing",
    "og": "capitan-hook-clienta", "hero": "capitan-hook-clienta", "hero_alt": "Guest helping herself at a table at Capitan Hook, social media content in Mallorca",
    "answer": (f"As a marketing agency for restaurants and hotels in Mallorca, we create original photos and videos, manage Instagram and TikTok and organise collaborations with influencers and the press "
               f"for restaurants, hotels and agroturismos in Mallorca. Social media management starts at €{P_REDES} a month."),
    "sections": [
        {"title": "Content creation", "id": "contenido", "image": ("izakaya-palma-sashimi", "Sashimi with edible flowers at Izakaya Palma, photographed by Maar Studio Creativo"),
         "html": "<p>We have photographers and videographers for every project, chosen to suit the style of your business. For restaurants, we do food photography: the dish, the kitchen and the dining room, lit and framed to make people hungry. We shoot at your restaurant or hotel: dishes, rooms, team, atmosphere and guests. Every shoot is planned to work on social media, your website, Google and ads, in both vertical and horizontal formats.</p>"},
        {"title": "Social media management", "id": "redes",
         "list": ["Strategy and monthly calendar aligned with your season.",
                  "Posts, reels and stories with copy in Spanish, Catalan or English.",
                  "Replies to comments and messages during agreed hours.",
                  "A monthly report on what has worked and what we are changing."]},
        {"title": "Influencers and press", "id": "influencers", "image": ("capitan-hook-amigas-aperol", "Friends with Aperol on the terrace at Capitan Hook, a content creator collaboration"),
         "html": "<p>We select creators with a genuine audience in Mallorca and in your markets, organise the visit and measure the results. As journalists, we also prepare press releases and handle contacts with local, travel and food media.</p>"},
    ],
    "prices_title": "Social media and content prices",
    "prices": [("Social media management", P_REDES, "per month, one social network with calendar, posts and stories"),
               ("Photo or video shoot", P_SESION, "per shoot at your venue, editing included"),
               ("Influencer and press campaign", P_INFLUENCERS, "per campaign, depending on the number of profiles and reach")],
    "prices_note": "Guide prices excluding VAT. We send you a fixed quote after the first call.",
    "cases_title": "Content and social media projects",
    "cases": ["izakaya", "capitan-hook", "yaa-yogurt"],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Social media and content designed to fill tables."},
        {"title": "Hotels and agroturismos", "href": "/hoteles-y-agroturismos/", "text": "Content that conveys the experience and drives bookings."},
        {"title": "Online advertising", "href": "/publicidad-online/", "text": "We take your best content to more people with Meta Ads."},
    ],
    "faqs": [
        ("How much does social media management for a restaurant in Mallorca cost?",
         f"With us it starts at €{P_REDES} a month for one social network, including strategy, calendar, posts, stories and a monthly report. The final price depends on the number of networks and posts."),
        ("Are photos and videos included in social media management?",
         "Shoots are quoted separately or included in a monthly plan, depending on what you need."),
        ("Which social networks do you manage?",
         "Mainly Instagram and TikTok, which is where people decide where to eat or stay. Facebook too, when it makes sense for your audience."),
        ("How do you choose influencers?",
         "By their genuine audience, not their follower count: where their audience lives, how it engages and whether it suits your business. Afterwards we measure visits, bookings and reach."),
        ("Can you help me get press coverage?",
         "Yes. Mar Fàbregas is a journalist, and we prepare press releases and media contacts whenever there is a story to tell, such as an opening, a new chef or a new season."),
    ],
},
{
    "path": "/publicidad-online/", "crumb": "Online advertising", "eyebrow": "Service", "is_service": True,
    "title": "Meta Ads and Google Ads for restaurants and hotels | Maar Studio Creativo",
    "description": f"Meta Ads and Google Ads campaigns for restaurants, hotels and agroturismos in Mallorca. Management from €{P_ADS}/month plus ad spend.",
    "h1": "Online advertising for restaurants and hotels in Mallorca: Meta Ads and Google Ads",
    "service_type": "Meta Ads and Google Ads management",
    "og": "kno-ma-sakes", "hero": "kno-ma-sakes", "hero_alt": "Selection of Japanese sakes at the Kno-ma counter, Mallorca",
    "answer": (f"As a marketing agency for restaurants and hotels in Mallorca, we run Meta Ads (Instagram and Facebook) and Google Ads campaigns so that restaurants, hotels and agroturismos in Mallorca "
               f"get bookings, calls and visits. Management starts at €{P_ADS} a month, plus ad spend."),
    "sections": [
        {"title": "Meta Ads: Instagram and Facebook", "id": "meta-ads", "image": ("capitan-hook-coche-clasico", "Guests arriving in a classic car at Capitan Hook, Mallorca"),
         "html": "<p>With Meta Ads we take your best content to people who don't know you yet: visitors already on the island or planning their trip, and residents in your area. Ideal for openings, new seasons, events and special menus.</p>"},
        {"title": "Google Ads", "id": "google-ads",
         "html": "<p>With Google Ads you appear when someone is actively searching: “restaurant in Palma”, “boutique hotel in Sóller”, “agroturismo with pool in Mallorca”. It is the most direct way to win bookings on your website.</p>"},
        {"title": "How we run campaigns", "id": "metodo",
         "list": ["We set the goal: bookings, calls, visits or followers.",
                  "We create the ads with original content, not stock photos.",
                  "We track conversions on your website and booking system wherever possible.",
                  "A clear monthly report and ongoing budget adjustments."]},
    ],
    "prices_title": "Online advertising prices",
    "prices": [("Meta Ads management", P_ADS, "per month, plus ad spend"),
               ("Google Ads management", P_ADS, "per month, plus ad spend")],
    "prices_note": "Guide prices excluding VAT. You pay the ad spend directly to Meta or Google, and we recommend a budget based on your goals.",
    "cases_title": "Projects with Meta Ads campaigns",
    "cases": ["mallorca-restaurant-week", "capitan-hook", "burc"],
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Campaigns to fill tables, in the low season too."},
        {"title": "Hotels and agroturismos", "href": "/hoteles-y-agroturismos/", "text": "Campaigns to win direct bookings."},
        {"title": "Social media and content", "href": "/redes-sociales-contenido-influencers/", "text": "The content that makes your ads work."},
    ],
    "faqs": [
        ("Which is better for a restaurant, Meta Ads or Google Ads?",
         "It depends on the goal. Meta Ads is great for catching the eye of people who don't know you yet; Google Ads captures people who are already searching for somewhere to eat or stay. Often the best option is to combine them."),
        ("How much should I spend on ads?",
         "We recommend a budget based on your goals and your season. Ad spend is paid directly to Meta or Google, separately from our management fee."),
        ("How much does campaign management cost?",
         f"From €{P_ADS} a month per platform, plus ad spend."),
        ("Can you measure how many bookings come from the ads?",
         "Yes, when your website or booking system allows it. If not, we measure calls, clicks to book and visits."),
    ],
},
{
    "path": "/seo-local/", "crumb": "Local SEO", "eyebrow": "Service", "is_service": True,
    "title": "Local SEO for restaurants and hotels in Mallorca | Maar Studio Creativo",
    "description": "Appear on Google Maps and in AI answers when people search for where to eat or stay in Mallorca. Google profile, reviews, website and content.",
    "h1": "Local SEO for restaurants and hotels in Mallorca",
    "service_type": "Local SEO and Google ranking",
    "og": "kno-ma-plato-autor", "hero": "kno-ma-plato-autor", "hero_alt": "Signature dish on a white background, food photography in Mallorca",
    "answer": (f"As a marketing agency for restaurants and hotels in Mallorca, we help your restaurant, hotel or agroturismo appear on Google Maps, in local searches and in the answers of artificial intelligence tools such as ChatGPT or Gemini. "
               f"Local SEO starts at €{P_SEO_MES}, both for setting up your Google profile and for the monthly service."),
    "sections": [
        {"title": "Why local SEO matters", "id": "por-que",
         "html": "<p>When someone searches for “restaurant near me”, “where to eat in Palma” or “agroturismo in Mallorca”, Google first shows a map with three businesses. And more and more people simply ask an AI. If your profile and website are not looked after, the booking goes to someone else.</p>"},
        {"title": "What is included", "id": "incluye",
         "list": ["Setting up your Google profile: categories, opening hours, photos, menu, booking links and posts.",
                  "A strategy to get more reviews and answer them well.",
                  "A review of your website: speed, copy, structured data and pages by service or area.",
                  "Consistent presence in local directories, guides and media.",
                  "Content written so AI tools understand you and mention you.",
                  "A monthly report on rankings, calls and visits from Google."]},
        {"title": "SEO for the age of artificial intelligence", "id": "ia",
         "html": "<p>Tools such as ChatGPT, Perplexity or Gemini recommend restaurants and hotels based on what they find online: your Google profile, your reviews, your website and what the media say about you. We work on all of these pieces at once so your business is a clear, reliable answer.</p>"},
    ],
    "prices_title": "Local SEO prices",
    "prices": [("Google profile set-up", P_SEO_PUESTA, "one-off payment"),
               ("Monthly local SEO", P_SEO_MES, "per month, with a monthly report")],
    "prices_note": "Guide prices excluding VAT. We send you a fixed quote after reviewing your profile and website.",
    "related": [
        {"title": "Restaurants", "href": "/restaurantes/", "text": "Local SEO so people find you when they search for somewhere to eat."},
        {"title": "Hotels and agroturismos", "href": "/hoteles-y-agroturismos/", "text": "SEO to appear when people search for somewhere to stay in your area."},
        {"title": "Social media and content", "href": "/redes-sociales-contenido-influencers/", "text": "Original photos that also improve your Google profile."},
    ],
    "faqs": [
        ("What is local SEO?",
         "It is the work that gets a business to appear on Google Maps and in search results for its area: Google profile, reviews, website and presence on other sites across the internet."),
        ("How long does local SEO take to show results?",
         "Setting up your Google profile usually shows results within a few weeks. Work on the website, reviews and mentions builds up over several months."),
        ("How can I get ChatGPT or Google to recommend my restaurant?",
         "With clear, consistent information on your website and Google profile, good reviews and mentions in media and guides. These are the sources artificial intelligence tools use."),
        ("How much does local SEO cost?",
         f"It starts at €{P_SEO_MES}, both for setting up your Google profile (one-off payment) and for monthly local SEO."),
        ("Do I need a new website to do local SEO?",
         "Not always. We review the one you have and tell you what to improve. If needed, we suggest specific changes."),
    ],
},
]

CONTACT = {
    "title": "Contact | Maar Studio Creativo, marketing in Mallorca",
    "description": "Tell us about your project or book a call with Maar Studio Creativo, a marketing agency for restaurants and hotels in Mallorca.",
    "h1": "Let's talk about your restaurant or hotel",
    "lead": "Tell us what you need and we'll get back to you within one or two working days. If you prefer, message us directly on WhatsApp.",
    "types": ["Restaurant", "Hotel", "Agroturismo", "Other"],
    "booking_text": "Drop us a message on WhatsApp and we'll find a time for a quick, no-obligation 20-minute call to get to know your business and see whether we're a good fit.",
}

BLOG = {
    "title": "Marketing blog for restaurants and hotels | Maar Studio Creativo",
    "description": "Marketing guides and tips for restaurants, hotels and agroturismos in Mallorca: social media, Google, advertising and press.",
    "h1": "Marketing blog for restaurants and hotels",
    "lead": "Practical guides for restaurants, hotels and agroturismos in Mallorca, based on what we see every day.",
    "categories": [("Restaurants", "how to fill tables all year round"), ("Hotels and agroturismos", "direct bookings and the shoulder season"),
                   ("Social media and content", "Instagram, TikTok, photos and videos"), ("Google and local SEO", "Google profile, reviews and artificial intelligence"),
                   ("Advertising", "Meta Ads and Google Ads")],
    "posts": [{'path': '/blog/restaurantes-google-maps-mallorca/', 'file': 'restaurantes-google-maps-mallorca', 'date': '2027-01-02', 'category': 'Restaurants', 'title': 'How to get your Mallorca restaurant on Google Maps', 'description': 'Social media is not enough: what to keep up to date on Google, your website, menu and reviews so people find your restaurant in Mallorca.', 'h1': 'How to get your restaurant on Google Maps in Mallorca (and why social media is not enough)', 'cover': 'burc-mallorca-mesa', 'cover_alt': 'A table at Burc in Mallorca with several dishes to share', 'faqs': [('Is Instagram enough to attract customers to a restaurant?', 'It helps people discover you, but many customers check Google before they book. If the profile or the menu is out of date, some of the work you put into social media is wasted.'), ("Why doesn't my restaurant appear on Google Maps?", 'First check that the profile is verified. If it is, the usual reasons are missing information, a category that is too general or a searcher who is too far away.'), ('How long does it take to see results?', 'Changes to the profile usually show within a few weeks. Reviews, the website and links take several months.')]},
              {"path": "/blog/como-elegir-agencia-marketing-restaurantes-hoteles-mallorca/", "file": "como-elegir-agencia-marketing", "date": "2026-12-08",
               "category": "Restaurants and hotels", "title": "How to choose a marketing agency for restaurants and hotels in Mallorca",
               "description": "What to look for and what to ask before hiring a marketing agency for your restaurant, hotel or agroturismo in Mallorca, with questions for the first meeting.",
               "h1": "How to choose a marketing agency for restaurants and hotels in Mallorca",
               "cover": "maar-studio-oficina", "cover_alt": "Moodboard and content planning at the Maar Studio Creativo studio",
               "faqs": [("How much does a marketing agency for a restaurant in Mallorca cost?", f"It depends on the services. As a guide, at Maar Studio Creativo social media management starts at €{P_REDES} a month and Meta Ads or Google Ads management at €{P_ADS} a month, plus ad spend. Always ask for a fixed quote in writing."),
                        ("Is a specialist hospitality agency better than a generalist one?", "For a restaurant or a hotel, a specialist usually gets the business faster: how bookings are decided, how much reviews and OTAs weigh, and the rhythm of the seasons. What matters is that they can show it with real work."),
                        ("What should restaurant or hotel marketing include?", "At the very least, original content, social media, a well-kept Google Business Profile and a clear website. Depending on the business, also online advertising, newsletters, influencers and press.")]},
              {'path': '/blog/hoteles-mallorca-temporada-baja/', 'file': 'hoteles-mallorca-temporada-baja', 'date': '2026-12-07', 'category': 'Hotels and agroturismos', 'title': 'Hotels in Mallorca in low season: how to fill your rooms | Maar Studio', 'description': 'A guide from a marketing agency specialised in hotels in Mallorca: how to fill your hotel or agroturismo in the low season and get more direct bookings.', 'h1': 'How to fill your hotel or agroturismo in Mallorca in the low season (and get more direct bookings)', 'cover': 'calo-des-moro-mallorca', 'cover_alt': 'Caló des Moro, a cove between cliffs in Santanyí, Mallorca', 'faqs': [('How can a hotel increase occupancy in the low season?', 'By giving travellers a concrete reason to come outside summer, creating packages with experiences instead of cutting prices, and promoting them two or three months ahead on social media, in newsletters and in ads.'), ('How can I get more direct bookings without relying on Booking?', 'With a fast website and a simple booking engine, a clear reason to book direct, a well-kept Google Business Profile and a newsletter to past guests, which is usually the most profitable direct channel.'), ('Why hire a marketing agency specialised in hotels in Mallorca?', 'Because it knows how stays on the island are decided, which markets travel in each season and which reasons work in winter, and it connects content, social media, SEO and advertising to win direct bookings.')]}],
}


# ---------------- Project pages: challenge and approach ----------------
CASE_STORY = {
    "mallorca-restaurant-week": {
        "challenge": "Mallorca Restaurant Week brings together some of the island's most notable restaurants. For the 2026 edition there were two goals: to promote the event as a whole and, at the same time, to give each participating restaurant its own share of the spotlight.",
        "approach": "We planned a social media strategy that presented the event as a whole while giving space to each restaurant, its cooking and its dining room. We backed it with Meta Ads campaigns planned to reach people beyond the event's existing followers.",
        "did": ["Social media strategy for the 2026 edition", "Management of the event's social media", "Meta Ads campaign planning and management"],
    },
    "kno-ma": {
        "challenge": "Omakase is hard to convey on a screen: a handful of seats, the chef right in front of you and a menu revealed piece by piece. Kno-ma is the only one in Mallorca, and the challenge was to get that precision and intimacy across to people who haven't been yet.",
        "approach": "We built the content around detail: the produce, the chef at work behind the counter and every piece shown as a moment of its own. A restrained, careful style that matches the experience inside.",
        "did": ["Social media management", "Content creation"],
    },
    "izakaya": {
        "challenge": "To help people who have never been to Izakaya understand, before they book, what they are going to experience: not just the food, but the atmosphere, the pace and the character of a high-end Japanese restaurant in Palma.",
        "approach": "We produced photo and video content with a careful, sensory eye: dishes such as the tuna tataki and the sashimi, the cocktails at the bar, the dining room and the people eating in it. Visuals that convey the restaurant's personality before the first bite.",
        "did": ["Photo and video content for social media"],
    },
    "capitan-hook": {
        "challenge": "A seafront restaurant with two very different audiences: holidaymakers and local diners. It needed a strong online presence that reached both throughout the season.",
        "approach": "We developed a social media strategy with original content built around what makes Capitan Hook unique: the terrace by the sea, the food and the feel of a meal with friends. Meta Ads campaigns took that content to more people across the season.",
        "did": ["Social media strategy", "Social media management", "Content creation", "Meta Ads campaigns during the season"],
    },
    "burc": {
        "challenge": "Our work centred on the summer season, when competition for attention is fiercest. The challenge was to gain visibility from the start and keep it up all summer.",
        "approach": "We created original content around what best defines Burc and took it to more people with Meta Ads campaigns. We also kept its photos and Google Business Profile up to date and replied to reviews, to strengthen its online presence.",
        "did": ["Social media management during the summer season", "Content creation", "Meta Ads campaigns", "Photo and Google Business Profile updates", "Replies to reviews"],
    },
    "the-battle-of-stars": {
        "challenge": "A charity golf tournament with well-known faces from sport, such as Rafa Nadal and Luis Milla, and a cause behind it: the fight against ALS and multiple sclerosis. The challenge was to make sure what happened on the course reached far beyond it and that the cause got the attention it deserved.",
        "approach": "We planned the communication in three stages: before, during and after the tournament. We told the story of the tournament through content that captured the energy of the event and the people taking part, and shared it on social media to raise the cause's profile.",
        "did": ["Digital communication before, during and after the tournament", "Content creation", "Social media management"],
    },
}
for _k, _v in CASE_STORY.items():
    CASES[_k].update(_v)


# ---------------- Página «Sobre Mar» ----------------
ABOUT_PAGE = {
 "title": "Mar Fàbregas, journalist and founder of Maar Studio Creativo",
 "description": "Mar Fàbregas is a journalist and the founder of Maar Studio Creativo, a marketing agency for restaurants and hotels in Mallorca. She previously worked in luxury hotel marketing, including at St. Regis Mardavall.",
 "h1": "Mar Fàbregas",
 "crumb": "About Mar",
 "eyebrow": "About Mar",
 "lead": "Journalist and founder of Maar Studio Creativo, a marketing agency for restaurants and hotels in Mallorca.",
 "sections": [
  [
   "Where I come from",
   "<p>Before founding the agency, I worked in the marketing departments of luxury hotels such as St. Regis Mardavall Mallorca Resort, and for brands such as Puro Group. So I know the industry from the inside: how guests decide, how they book and what each season needs.</p>"
  ],
  [
   "A journalist's eye",
   "<p>I'm a journalist by training, and it shows in how I work. I look for the story behind each restaurant and each hotel, and tell it well, on the right channel and in each guest's language.</p>"
  ],
  [
   "Maar Studio Creativo",
   "<p>Maar Studio Creativo is a marketing agency for restaurants and hotels in Mallorca. We run social media, create original photo and video content, and manage Meta Ads campaigns, newsletters and local SEO for restaurants, hotels and agroturismos on the island. We have worked with <a href=\"/proyectos/mallorca-restaurant-week/\">Mallorca Restaurant Week</a>, <a href=\"/proyectos/kno-ma/\">Kno-ma</a>, <a href=\"/proyectos/izakaya/\">Izakaya</a>, <a href=\"/proyectos/capitan-hook/\">Capitan Hook</a>, <a href=\"/proyectos/burc/\">Burc</a> and <a href=\"/proyectos/the-battle-of-stars/\">The Battle of Stars</a>.</p><p>We're your outsourced marketing team: strategy, content and results, from Mallorca.</p>"
  ]
 ]
}
