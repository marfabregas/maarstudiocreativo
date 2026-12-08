# Cómo se genera la web

La web es HTML estático. Las páginas se generan con un script de Python a partir de los textos.

- Textos, precios y casos: `_build/contenido.py`
- Plantillas y datos estructurados (schema): `_build/build.py`
- Textos legales: `_build/legal/`
- Estilos: `assets/css/site.css`
- Fotos optimizadas (WebP, 800 y 1600 px): `assets/img/`
- Vídeo de portada: `assets/video/` (ver LEEME.md)

Para regenerar después de un cambio (necesita Python 3 y Pillow):

    python3 _build/build.py

Esto reescribe los `index.html` de cada página, `sitemap.xml` y `llms.txt`.
`_build/` e `_interno/` no se sirven en la web (bloqueados en `.htaccess`).

`sitemap.xml` solo cambia la fecha (`lastmod`) de las páginas cuyo HTML ha cambiado en esa generación.
Las redirecciones 301 de direcciones antiguas están en `.htaccess`.
