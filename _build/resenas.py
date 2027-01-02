# -*- coding: utf-8 -*-
"""Reseñas de Google que salen en la portada, debajo de la foto de Mar.

- Texto fijo: no se actualiza solo. Al añadir una reseña o cambiar la nota, editar aquí y regenerar la web.
- "orig" es el idioma en que se escribió: ahí va el texto tal cual. En los demás idiomas va la traducción,
  y la web añade sola el aviso «Traducida del…» con el original.
- No inventar ni retocar reseñas: solo las que están en la ficha.
"""

FICHA = "https://share.google/210k1uz6YpfDSs0L2"
TOTAL = 10  # reseñas en la ficha (2027-01-02)
NOTA = {"es": "5,0", "ca": "5,0", "en": "5.0"}

RESENAS = [
    {"name": "Joan Nicolau Santandreu", "orig": "es", "text": {
        "es": "Muy buena profesional con mucho criterio y buen gusto, sin duda la recomendaría para cualquier trabajo.",
        "ca": "Molt bona professional, amb molt de criteri i bon gust. La recomanaria sens dubte per a qualsevol feina.",
        "en": "Very professional, with great judgement and good taste. I’d recommend her without hesitation for any project."}},
    {"name": "Miquel Llaneras", "orig": "es", "text": {
        "es": "Muy buena experiencia con Mar. Trabajo serio, buenas ideas y siempre disponible para resolver dudas. Totalmente recomendable.",
        "ca": "Molt bona experiència amb la Mar. Feina seriosa, bones idees i sempre disponible per resoldre dubtes. Totalment recomanable.",
        "en": "A great experience working with Mar. Professional work, good ideas and always on hand to answer questions. Highly recommended."}},
]

T = {
    "es": {"label": "Reseñas", "title": "Lo que dicen de nosotros", "count": "{n} reseñas en Google", "source": "Reseña en Google",
           "all": "Ver todas en Google", "see": "Ver original", "quotes": "«»",
           "from": {"ca": "Traducida del catalán", "en": "Traducida del inglés"}},
    "ca": {"label": "Ressenyes", "title": "El que diuen de nosaltres", "count": "{n} ressenyes a Google", "source": "Ressenya a Google",
           "all": "Veure-les totes a Google", "see": "Veure l'original", "quotes": "«»",
           "from": {"es": "Traduïda del castellà", "en": "Traduïda de l'anglès"}},
    "en": {"label": "Reviews", "title": "What people say about us", "count": "{n} reviews on Google", "source": "Google review",
           "all": "See them all on Google", "see": "See original", "quotes": "“”",
           "from": {"es": "Translated from Spanish", "ca": "Translated from Catalan"}},
}
