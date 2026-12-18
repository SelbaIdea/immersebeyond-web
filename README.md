# ImmerseBeyond — propuesta de web renovada

Propuesta de rediseño de [immersebeyond.com](https://immersebeyond.com) preparada por **SELBA I.D.E.A.**
Mantiene la estética de la web actual (tipografía Poppins, texto blanco centrado sobre el mar, cabecera turquesa al hacer scroll, botones píldora azul marino y pie azul) y corrige los problemas detectados en la auditoría SEO del 18/12/2026.

Es una web estática (HTML + CSS + JS sin dependencias). Se puede publicar en Vercel, Netlify, GitHub Pages o en cualquier hosting.

## Qué cambia respecto a la web actual

### Estética «inmersión» (diciembre 2026)
- Paleta: azul abismo `#0a1e2e`, turquesa de marca `#0e96b8`, acento arena `#e9c46a` en los botones principales.
- Titulares en **Fraunces** (serif, alojada en `assets/fonts/`, licencia OFL) y texto en Poppins.
- Al bajar por la página el fondo se oscurece y un medidor lateral marca la profundidad (0 a 30 m).
- Bloque de confianza (PADI Course Director, de bautizo a instructor, Tossa, Mar Rojo y Maldivas) y bloque «Regala una inmersión» en la home.
- Botón flotante de WhatsApp preparado: se activa al rellenar `WHATSAPP` en `tools/build.py`.

### Vídeo real de mar y buceo
- Todas las cabeceras llevan **vídeo de fondo** (mar, arrecifes, bancos de peces, buceadores) en lugar de fotos fijas.
- En **Sobre nosotros → Quién hay detrás** hay un reproductor de vídeo y enlaces al Instagram de ImmerseBeyond y a un reel.
- Los vídeos se cargan solo cuando se acercan a la pantalla, se pausan al salir y muestran una imagen fija si el usuario tiene activado «reducir movimiento».

### SEO (puntos de la auditoría)
| Problema detectado | Solución en esta versión |
|---|---|
| Sin meta description | Descripción única en cada página |
| Títulos de una palabra | Títulos con palabra clave y marca (≤ 60 caracteres) |
| Home sin H1 / encabezados desordenados | Un H1 por página y jerarquía H2/H3 coherente |
| Páginas de plantilla y duplicadas en el índice | Eliminadas y redirigidas con 301 (`vercel.json` / `_redirects`) |
| Sorteo caducado enlazado desde la home | Retirado del menú y redirigido a la home |
| Sin datos estructurados | JSON-LD: Organization, WebSite, BreadcrumbList, FAQPage, Course, TouristTrip, AboutPage, ContactPage |
| Páginas huérfanas (Primera vez, Maldivas…) | Menú «Experiencias» con todas ellas y tarjetas en la home |
| Contenido escaso en Tossa de Mar | Texto ampliado, pasos y preguntas frecuentes |
| Alt de imágenes en inglés o vacíos | Alt descriptivos en español |
| Sin og:image ni og:description | Open Graph y Twitter Card completos en todas las páginas |
| Sitemap con 25 URLs (incluida basura) | `sitemap.xml` limpio con 14 páginas reales y prioridades |
| Selector de idioma con un solo idioma | Eliminado |

### Versión en inglés
- Selector de idioma arriba a la derecha (bandera + flecha, como en la web original). Al elegir *English* se carga la misma página en inglés y toda la navegación sigue en inglés; al volver a *Español*, igual.
- Las páginas en inglés están en `/en/` con URLs propias en inglés (`/en/tossa-de-mar`, `/en/diving-courses`, `/en/red-sea`…), con su propio título, descripción y datos estructurados.
- Cada página enlaza a su versión en el otro idioma con `hreflang` (y `x-default` en español), también en `sitemap.xml`, para que Google muestre a cada visitante la versión de su idioma.
- Los textos legales en inglés llevan una nota indicando que, en caso de discrepancia, prevalece la versión en español.

### Otros
- Tipografía Poppins alojada en la propia web (sin Google Fonts → sin cookies ni transferencias de IP a terceros).
- Menú accesible (teclado, `aria-expanded`, Esc para cerrar) y menú móvil.
- Formulario de contacto con casilla de privacidad (RGPD) y antispam.
- Sello «Diseñado por SELBA I.D.E.A.» en el pie.

## Estructura

```
index.html, realidad.html, experiencias-de-realidad.html, primera-vez.html,
espana.html, formaciones.html, egipto.html, maldivas.html, sobre-nosotros.html,
contacto.html, aviso-legal.html, politica-de-privacidad.html,
politica-de-cookies.html, condiciones-de-reserva.html, 404.html
en/                        las mismas páginas en inglés
assets/css/styles.css      estilos
assets/js/main.js          menú, vídeos, animaciones y formulario
assets/fonts/              Poppins (woff2)
assets/img/                logotipo, favicon e imagen para redes
assets/selba/              sello SELBA I.D.E.A.
tools/build.py             genera todas las páginas y el sitemap
sitemap.xml, robots.txt, vercel.json, _redirects
```

Las páginas se generan con `python3 tools/build.py`. Para cambiar el menú, el pie, los títulos SEO o los textos, edita `tools/build.py` y vuelve a ejecutarlo.

Las URLs son las mismas que las de la web actual (`/espana`, `/egipto`, `/sobre-nosotros`…) para no perder posicionamiento. Vercel y Netlify sirven `espana.html` como `/espana` automáticamente (`cleanUrls`).

## Ver en local

Desde la carpeta del proyecto, en el Terminal:

```
python3 tools/serve.py
```

Se abre `http://localhost:8000` en el navegador (Ctrl+C para parar). También vale `npx serve .`.
No abras los `.html` con doble clic: las rutas (`/assets/…`, `/espana`) necesitan un servidor.

## Publicar

- **Vercel:** importar el repositorio y desplegar (sin configuración extra; usa `vercel.json`).
- **Netlify:** importar el repositorio; el formulario de contacto funciona con Netlify Forms y las redirecciones con `_redirects`.
- **Otro hosting:** subir los archivos tal cual y configurar las redirecciones de `_redirects` en el servidor.

## Pendiente de validar con el cliente antes de publicar

1. **Vídeos:** son grabaciones reales de buceo de [Pexels](https://www.pexels.com/license/) (uso comercial gratuito, sin atribución obligatoria), enlazadas desde su CDN y listadas en `PEXELS` dentro de `tools/build.py`. Todas pasan por el mismo etalonaje (CSS) y se funden con el fondo. Lo ideal sigue siendo sustituirlas por grabaciones propias de Román, alojadas en el repositorio o en un CDN propio.
2. **Fotos:** las fotos propias de ImmerseBeyond se cargan desde el CDN actual de Hostinger (`assets.zyrosite.com`). Si se da de baja Hostinger hay que descargarlas y guardarlas en `assets/img/`. Las fotos de Unsplash son las mismas que usa la web actual.
3. **Traducción al inglés:** revisarla con Román (sobre todo su historia personal en *About us*), por si quiere matizar algo.
4. **Textos nuevos:** las secciones «Bucear en la Costa Brava», «Cómo es una salida» y las preguntas frecuentes de `/espana` son nuevas. Revisar que encajan con cómo trabaja Román. Añadir precios orientativos y nombres de puntos de inmersión si es posible.
5. **Mar Rojo:** la web actual indica «12 al 19 de septiembre» y «Año 2027 (consultar)». Confirmar las fechas exactas.
6. **Páginas no migradas:** `/raja-ampat`, `/mapa-de-realidades` y `/aliados` están en el sitemap actual pero no se han incluido. `/mar-rojo-resort` tampoco. Decidir si se migran o se redirigen.
7. **Sorteo 2026:** sus bases legales se han retirado (el sorteo terminó el 06/05/2026). Si se quieren conservar, recuperar la página y marcarla como `noindex`.
8. **Formulario:** en Netlify funciona solo. En otro hosting, poner en el `action` del formulario un servicio como Formspree; sin `action`, abre el correo del usuario con la consulta ya escrita.
9. **Política de cookies:** se ha copiado tal cual. Menciona Google Analytics y YouTube, que esta versión no usa. Si se añade analítica, hará falta un banner de consentimiento.
10. **SEO local:** crear el Perfil de Empresa de Google y dar de alta el dominio en Google Search Console tras publicar.
