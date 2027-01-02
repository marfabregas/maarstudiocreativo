# Cómo se genera la web

La web es HTML estático. Las páginas se generan con un script de Python a partir de los textos.

- Textos, precios y casos: `_build/contenido.py`
- Plantillas y datos estructurados (schema): `_build/build.py`
- Reseñas de Google de la portada: `_build/resenas.py`
- Textos legales: `_build/legal/`
- Estilos: `assets/css/site.css`
- Fotos optimizadas (WebP, 800 y 1600 px): `assets/img/`
- Vídeo de portada: `assets/video/` (ver LEEME.md)

Para regenerar después de un cambio (necesita Python 3 y Pillow):

    python3 _build/build.py

Esto reescribe los `index.html` de cada página, `sitemap.xml`, `llms.txt` y las portadas en Markdown
(`index.md`, `ca/index.md`, `en/index.md`), que `.htaccess` entrega solo a los agentes de IA que piden `text/markdown`.
`_build/` e `_interno/` no se sirven en la web (bloqueados en `.htaccess`).

`sitemap.xml` solo cambia la fecha (`lastmod`) de las páginas cuyo HTML ha cambiado en esa generación.
Las redirecciones 301 de direcciones antiguas están en `.htaccess`.

IndexNow: el archivo de la clave está en la raíz (`e3ac8107780c5cc3ec6980c25ccb1601.txt`).
En cada publicación que cambia el sitemap, GitHub Actions avisa a Bing y otros buscadores de las páginas
nuevas o cambiadas (`.github/workflows/indexnow.yml`, `_build/indexnow.py`). Para enviar todas a mano:
pestaña Actions → IndexNow → Run workflow → marcar «Enviar todas».
