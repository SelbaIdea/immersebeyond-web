#!/usr/bin/env python3
"""Genera las páginas HTML de la web de ImmerseBeyond.

Uso:  python3 tools/build.py
Escribe cada página en la raíz del repositorio (index.html, espana.html…),
además de sitemap.xml. Cabecera, pie y metadatos SEO salen de aquí, así
que para cambiar el menú o el pie basta con editar este archivo.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://immersebeyond.com"
FECHA = "2026-12-18"
EMAIL = "info@immersebeyond.com"
INSTAGRAM = "https://www.instagram.com/immersebeyond/"
REEL = "https://www.instagram.com/reel/DXpWSZuMvn5/"
OG_IMG = SITE + "/assets/img/og-immersebeyond.jpg"


# ---------------------------------------------------------------- medios
def U(pid, w=1920):
    """Foto de Unsplash (las mismas que usa la web actual)."""
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=70"


def Z(fname, w=1200):
    """Foto propia de ImmerseBeyond alojada en el CDN actual de Hostinger."""
    return f"https://assets.zyrosite.com/cdn-cgi/image/format=auto,w={w}/m7VDBbo2QNCzlV5Y/{fname}"


def MK(vid):
    """Vídeo libre de derechos de Mixkit (licencia gratuita, uso comercial)."""
    return f"https://assets.mixkit.co/videos/{vid}/{vid}-720.mp4"


MAR_CALMA = U("photo-1468581264429-2548ef9eb732")
OLAS = U("photo-1527100673774-cce25eafaf7f")
BANCO_PECES = U("photo-1583212292454-1fe6229603b7")
ARRECIFE = U("photo-1651871756929-09d7bde4e97d")
PLAYA_MALDIVAS = U("photo-1574887184668-87f9ef1461a5")

FOTO = {
    "barco": Z("img_5858-AoP4novV88h7bODa.jpg"),
    "equipo": Z("img_3394-1-YrD498JvnDT0XZqb.jpg"),
    "selfie": Z("image_123650291-YbN4vRaBrzFPZG5V.JPG"),
    "descenso": Z("img_0688-A1azoWw7yesRO5jW.jpg"),
    "briefing_costa": Z("img_3402-1-AQEeQwy5jWfw46lZ.jpg"),
    "briefing_mapa": Z("img_4067-Y4LPowVN8ecxXz5Z.jpg"),
    "briefing_risas": Z("img_4181-1-AoP4nV3nVWiG18Xg.JPG"),
    "briefing_grupo": Z("img_4182-1-mjE48pjzWxS1aNkW.JPG"),
    "fotosub": Z("img_0687-ALp20NnaV2i0z7Ka.jpg"),
}


def bg_video(src, poster, first=False):
    pre = "metadata" if first else "none"
    return (f'<video class="scene__bg" muted loop playsinline preload="{pre}" '
            f'poster="{poster}" data-src="{src}" data-autoplay aria-hidden="true" tabindex="-1"></video>')


def bg_img(src, alt=""):
    return f'<img class="scene__bg" src="{src}" alt="{alt}" loading="lazy" decoding="async">'


# ---------------------------------------------------------------- iconos
ICON_IG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
           '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>'
           '<circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>')
ICON_MAIL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
             '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>')
ICON_PLAY = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
             '<circle cx="12" cy="12" r="9"/><path d="m10 8.5 5.5 3.5-5.5 3.5z" fill="currentColor"/></svg>')
CARET = '<svg viewBox="0 0 10 6" aria-hidden="true"><path d="M0 0h10L5 6z" fill="currentColor"/></svg>'
BURGER = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
          '<path d="M3 6h18M3 12h18M3 18h18"/></svg>')

# ---------------------------------------------------------------- menú
EXPERIENCIAS = [
    ("/experiencias-de-realidad", "Todas las experiencias"),
    ("/primera-vez", "Bautizo de buceo"),
    ("/espana", "Salidas de buceo en Tossa de Mar"),
    ("/formaciones", "Cursos de buceo PADI"),
    ("/egipto", "Viaje de buceo al Mar Rojo"),
    ("/maldivas", "Maldivas en isla local"),
]
EXP_PATHS = {p for p, _ in EXPERIENCIAS}


def header(path):
    def cur(p):
        return ' aria-current="page"' if p == path else ""
    sub = "".join(f'<li><a href="{p}"{cur(p)}>{t}</a></li>' for p, t in EXPERIENCIAS)
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="header">
  <div class="header__bar">
    <nav class="nav" aria-label="Principal">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú">{BURGER}</button>
      <ul class="nav__list" id="menu">
        <li><a class="nav__link" href="/realidad"{cur("/realidad")}>Realidad</a></li>
        <li class="nav__item--sub">
          <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="submenu-exp">Experiencias {CARET}</button>
          <ul class="nav__sub" id="submenu-exp">{sub}</ul>
        </li>
        <li><a class="nav__link" href="/sobre-nosotros"{cur("/sobre-nosotros")}>Sobre nosotros</a></li>
        <li><a class="nav__link" href="/contacto"{cur("/contacto")}>Contacto</a></li>
      </ul>
    </nav>
    <a class="header__logo" href="/" aria-label="ImmerseBeyond, ir al inicio">
      <img src="/assets/img/logo-immersebeyond-blanco.png" alt="ImmerseBeyond" width="600" height="297">
    </a>
    <div class="header__cta"><a class="btn btn--solid btn--sm" href="/contacto">Reserva ya</a></div>
  </div>
</header>'''


def footer():
    exp = "".join(f'<li><a href="{p}">{t}</a></li>' for p, t in EXPERIENCIAS[1:])
    return f'''<footer class="footer">
  <img class="footer__logo" src="/assets/img/logo-immersebeyond-blanco.png" alt="ImmerseBeyond" width="600" height="297" loading="lazy">
  <p>Buceo, formación y viajes de buceo · Beyond the Surface</p>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <div class="footer__social">
    <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="ImmerseBeyond en Instagram (abre en una pestaña nueva)">{ICON_IG}</a>
    <a href="mailto:{EMAIL}" aria-label="Escribir un correo a ImmerseBeyond">{ICON_MAIL}</a>
  </div>
  <ul class="footer__nav" aria-label="Experiencias">{exp}<li><a href="/sobre-nosotros">Sobre nosotros</a></li><li><a href="/contacto">Contacto</a></li></ul>
  <p class="footer__legal">© 2026 ImmerseBeyond — Beyond the Surface ·
    <a href="/aviso-legal">Aviso legal</a> ·
    <a href="/politica-de-privacidad">Política de privacidad</a> ·
    <a href="/politica-de-cookies">Política de cookies</a> ·
    <a href="/condiciones-de-reserva">Condiciones de reserva</a></p>
  <div class="footer__sello">
    <!-- Sello estándar SELBA I.D.E.A. (ver /assets/selba/selba-sello.css) -->
    <a class="selba-sello" href="https://www.selbaidea.com/" target="_blank" rel="noopener" aria-label="Diseñado por SELBA I.D.E.A. (abre en una pestaña nueva)">
      <img class="selba-sello__simbolo" src="/assets/selba/selba-icono.png" alt="" width="16" height="16">
      <span class="selba-sello__texto">Diseñado por <strong>SELBA I.D.E.A.</strong></span>
    </a>
  </div>
</footer>'''


ORG = {
    "@type": "Organization",
    "@id": SITE + "/#organizacion",
    "name": "ImmerseBeyond",
    "alternateName": "ImmerseBeyond — Beyond the Surface",
    "url": SITE + "/",
    "logo": SITE + "/assets/img/logo-immersebeyond-azul.png",
    "image": OG_IMG,
    "email": EMAIL,
    "slogan": "Beyond the Surface",
    "description": "Experiencias de buceo, formación PADI y viajes de buceo: salidas en Tossa de Mar (Costa Brava), "
                   "viajes al Mar Rojo y Maldivas.",
    "founder": {"@type": "Person", "name": "Román García Zamora", "jobTitle": "Instructor de buceo"},
    "areaServed": [{"@type": "Place", "name": "Tossa de Mar, Costa Brava"}, {"@type": "Country", "name": "España"}],
    "knowsAbout": ["Buceo", "Cursos de buceo PADI", "Bautizo de buceo", "Viajes de buceo", "Vida a bordo"],
    "sameAs": [INSTAGRAM],
}


def breadcrumb(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
            for i, (p, n) in enumerate(items)
        ],
    }


def page(path, title, desc, body, extra_ld=None, crumbs=None, noindex=False, og_type="website"):
    canon = SITE + (path if path != "/" else "/")
    graph = [ORG]
    if path == "/":
        graph.append({"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": "ImmerseBeyond",
                      "inLanguage": "es", "publisher": {"@id": SITE + "/#organizacion"}})
    if crumbs:
        graph.append(breadcrumb([("/", "Inicio")] + crumbs))
    if extra_ld:
        graph.extend(extra_ld)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0b2447">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/img/favicon-48.png">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/img/favicon-512.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="ImmerseBeyond">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logotipo de ImmerseBeyond sobre fondo azul océano">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMG}">
<meta name="twitter:image:alt" content="Logotipo de ImmerseBeyond sobre fondo azul océano">
<link rel="preload" href="/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://assets.mixkit.co" crossorigin>
<link rel="stylesheet" href="/assets/css/styles.css">
<link rel="stylesheet" href="/assets/selba/selba-sello.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(path)}
<main id="contenido">
{body}
</main>
{footer()}
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


PAGES = []


def add(path, fname, title, desc, body, **kw):
    PAGES.append((path, fname, page(path, title, desc, body, **kw), kw.get("noindex", False)))


# ================================================================ INICIO
home = f'''
<section class="scene scene--hero scene--light">
  {bg_video(MK(35659), MAR_CALMA, first=True)}
  <div class="scene__inner">
    <img class="hero-logo" src="/assets/img/logo-immersebeyond-blanco.png" alt="" width="600" height="297">
    <h1 class="hero-title">Buceo en la Costa Brava, cursos de buceo y viajes de buceo con sentido</h1>
    <p class="lead"><strong>Comienza a formar parte</strong></p>
    <div class="btn-row">
      <a class="btn btn--outline" href="/realidad">Sumérgete</a>
      <a class="btn btn--solid" href="/contacto">Reserva ya</a>
    </div>
  </div>
  <span class="scroll-cue" aria-hidden="true"></span>
</section>

<section class="scene scene--tall">
  {bg_video(MK(1164), OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Más allá de la superficie...</h2>
    <p class="lead">Un proyecto pionero que explora distintas formas de vivir para recuperar el sentido de pertenencia a uno mismo y al mundo.</p>
    <a class="btn btn--outline" href="/sobre-nosotros">Sumergirse</a>
  </div>
</section>

<section class="band" aria-labelledby="exp-titulo">
  <div class="wrap">
    <div class="center reveal">
      <span class="kicker">¿Quieres saber más?</span>
      <h2 id="exp-titulo">Experiencias de realidad</h2>
      <p class="lead">Formaciones de buceo, salidas y viajes donde la realidad se vive de manera práctica.</p>
    </div>
    <div class="grid grid--2" style="margin-top:2.5rem">
      <a class="card card--link reveal" href="/primera-vez">
        <img src="{Z('img_0688-A1azoWw7yesRO5jW.jpg', 900)}" alt="Buceador descendiendo por un cabo en aguas azules" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Sin experiencia</span><h3>Bautizo de buceo</h3><p>Respira, flota, siente. Tu primera inmersión, en agua tranquila y con instructor a tu lado.</p><span class="card__more">Descubrir</span></div>
      </a>
      <a class="card card--link reveal" href="/espana">
        <img src="{MAR_CALMA.replace('w=1920', 'w=900')}" alt="Mar en calma frente a la costa" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Mayo – septiembre</span><h3>Salidas de buceo en Tossa de Mar</h3><p>Inmersiones desde playa y desde barco en la Costa Brava.</p><span class="card__more">Ver salidas</span></div>
      </a>
      <a class="card card--link reveal" href="/formaciones">
        <img src="{FOTO['briefing_mapa'].replace('w=1200', 'w=900')}" alt="Instructor explicando la inmersión a sus alumnos frente a un mapa del punto de buceo" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">De cero a pro</span><h3>Cursos de buceo PADI</h3><p>Desde tu primer curso hasta Divemaster e instructor, con un PADI Course Director.</p><span class="card__more">Ver cursos</span></div>
      </a>
      <a class="card card--link reveal" href="/egipto">
        <img src="{U('photo-1651871756929-09d7bde4e97d', 900)}" alt="Arrecife de coral lleno de peces en el Mar Rojo" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Viajes</span><h3>Mar Rojo y Maldivas</h3><p>Vida a bordo por Las Joyas del Sur y vida en isla local en Maldivas.</p><span class="card__more">Ver viajes</span></div>
      </a>
    </div>
  </div>
</section>

<section class="scene scene--deep">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow">
    <div class="reveal">
      <h2>Misión</h2>
      <p class="lead"><strong>Nuestra misión es conocer cada vez más el mundo que habitamos y nuestro lugar en él.</strong></p>
      <p>Creemos que solo se protege aquello de lo que uno se siente parte.</p>
      <p>Vivimos en una época donde cada vez tenemos más información. Pero esta, por sí sola, no despierta el sentimiento de sentirnos parte de nosotros mismos y del mundo que habitamos.</p>
      <p>Por eso, en ImmerseBeyond buscamos cerrar esa distancia.</p>
      <p><strong>¿Cómo lo hacemos?</strong><br>A través de experiencias inmersivas, dentro y fuera del agua, para acompañar a las personas a descubrir cada vez más el mundo en que vivimos.</p>
    </div>
    <hr class="divider">
    <div class="reveal">
      <h2>Visión</h2>
      <p>Nuestra visión es convertir ImmerseBeyond en un proyecto referente en exploración, consciencia y sentido de pertenencia con la realidad.</p>
      <p>Aspiramos a crear una comunidad de personas que no solo viajen o aprendan, sino que experimenten, comprendan y habiten la vida de forma más profunda y responsable.</p>
      <p>Porque hoy en día hay muchas formas de “desconectar” del día a día, pero cada vez menos espacios que acompañen a formar parte de la vida que vivimos y el mundo que habitamos.</p>
    </div>
  </div>
</section>

<section class="scene scene--tall">
  {bg_video(MK(44976), BANCO_PECES)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Sumérgete en la realidad...</h2>
    <p class="lead">Entendemos que existen tantas realidades como seres que la habitan.</p>
    <p>Por eso te proponemos sumergirte en diferentes realidades para aprender a habitar la tuya con más consciencia, coherencia y sentido de pertenencia.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/experiencias-de-realidad">Ver experiencias</a><a class="btn btn--solid" href="/contacto">Reserva ya</a></div>
  </div>
</section>
'''
add("/", "index.html", "Buceo en Costa Brava y viajes de buceo · ImmerseBeyond",
    "Cursos de buceo, salidas en Tossa de Mar y viajes de buceo al Mar Rojo y Maldivas. Experiencias de inmersión con instructor PADI. Reserva tu plaza.",
    home)

# ================================================================ REALIDAD
realidad = f'''
<section class="scene scene--hero">
  {bg_video(MK(4466), OLAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">ImmerseBeyond</span>
    <h1>Realidad</h1>
    <p class="lead">ImmerseBeyond trabaja la relación del ser humano con la realidad.</p>
    <p>Entendemos que existen tantas realidades como personas que las habitan.</p>
    <p>Por eso te proponemos sumergirte en diferentes realidades para aprender a habitar la tuya con más consciencia, coherencia y sentido de pertenencia.</p>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow center reveal">
    <h2>Experiencias de realidad</h2>
    <p class="lead"><strong>La vía de la acción</strong></p>
    <p>Buceo, viajes y formaciones donde la realidad se vive.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/experiencias-de-realidad">Ver experiencias</a></div>
  </div>
  <div class="wrap" style="margin-top:3rem">
    <div class="grid grid--3">
      <div class="card reveal"><h3><a href="/primera-vez">Bautizo de buceo</a></h3><p>Tu primera vez bajo el agua, sin experiencia previa y con un instructor pegado a ti.</p></div>
      <div class="card reveal"><h3><a href="/espana">Salidas en Tossa de Mar</a></h3><p>Buceo desde playa y desde barco en la Costa Brava, de mayo a septiembre.</p></div>
      <div class="card reveal"><h3><a href="/formaciones">Cursos PADI</a></h3><p>Iníciate, mejora tu nivel o hazte profesional, con teoría digital a tu ritmo.</p></div>
    </div>
  </div>
</section>
<section class="scene">
  {bg_img(BANCO_PECES)}
  <div class="scene__inner reveal"><h2>La inmersión empieza aquí.</h2><a class="btn btn--solid" href="/contacto">Reserva ya</a></div>
</section>
'''
add("/realidad", "realidad.html", "Realidad: buceo para habitar tu vida · ImmerseBeyond",
    "ImmerseBeyond trabaja la relación del ser humano con la realidad a través del buceo, los viajes y la formación. Descubre nuestras experiencias de realidad.",
    realidad, crumbs=[("/realidad", "Realidad")])

# ================================================================ EXPERIENCIAS
exper = f'''
<section class="scene scene--hero">
  {bg_video(MK(12816), ARRECIFE, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Buceo, naturaleza y cultura</span>
    <h1>Experiencias de realidad</h1>
    <p class="lead">En <strong>ImmerseBeyond</strong> no organizamos viajes, diseñamos <strong>contextos</strong>.</p>
    <p>Creamos experiencias de realidad: actividades conscientes de buceo, naturaleza y cultura que dejan huella.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow center reveal">
    <p class="lead">Cada aventura es más que visitar un lugar. Es un espacio para <strong>observarte</strong> y <strong>ampliar tu mirada</strong> sobre lo que significa vivir en conexión con el planeta.</p>
    <p>Nuestro método de <strong>transformación inmersiva</strong> convierte cada inmersión, cada conversación y cada encuentro con la naturaleza en una oportunidad para entrenar la calma, la presencia y el sentido de pertenencia.</p>
  </div>
  <div class="wrap" style="margin-top:3rem">
    <h2 class="center reveal">Método de transformación inmersiva</h2>
    <ol class="steps">
      <li class="reveal"><h3>Descenso</h3><p>El cambio de contexto modifica la percepción. Distancia cultural, logística, social y del ecosistema generan nuevas preguntas.</p></li>
      <li class="reveal"><h3>Buceo</h3><p>Presencia y pertenencia dentro y fuera del agua. Buceo responsable, observación del entorno marino y de uno mismo dentro de él, reducción de estímulos artificiales. Pero también relación con el grupo, la cultura local y su día a día.</p></li>
      <li class="reveal"><h3>Ascenso</h3><p>Integración de lo observado para volver con una mirada más amplia y coherente.</p></li>
    </ol>
  </div>
</section>

<section class="band band--abismo" aria-labelledby="exp-lista">
  <div class="wrap">
    <h2 id="exp-lista" class="center reveal">Elige tu experiencia</h2>
    <div class="grid grid--3" style="margin-top:2rem">
      <a class="card card--link reveal" href="/primera-vez">
        <img src="{Z('img_0688-A1azoWw7yesRO5jW.jpg', 700)}" alt="Buceador descendiendo por un cabo hacia el azul" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Nivel 0 · La superficie</span><h3>Bautizo de buceo</h3><p>Para quien nunca ha buceado.</p><span class="card__more">Ver</span></div>
      </a>
      <a class="card card--link reveal" href="/espana">
        <img src="{MAR_CALMA.replace('w=1920', 'w=700')}" alt="Mar en calma en la costa" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">España</span><h3>Salidas de buceo en Tossa de Mar</h3><p>Costa Brava, de mayo a septiembre.</p><span class="card__more">Ver</span></div>
      </a>
      <a class="card card--link reveal" href="/formaciones">
        <img src="{FOTO['briefing_risas'].replace('w=1200', 'w=700')}" alt="Alumnos de buceo junto al instructor antes de entrar al agua" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">España</span><h3>Formaciones de buceo</h3><p>Cursos PADI de cero a profesional.</p><span class="card__more">Ver</span></div>
      </a>
      <a class="card card--link reveal" href="/egipto">
        <img src="{U('photo-1702381964715-dcb5667a92f1', 700)}" alt="Tiburón nadando en aguas abiertas del Mar Rojo" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Nivel 1 · El descenso</span><h3>Mar Rojo, Egipto</h3><p>Vida a bordo · Año 2027 (consultar).</p><span class="card__more">Ver</span></div>
      </a>
      <a class="card card--link reveal" href="/maldivas">
        <img src="{PLAYA_MALDIVAS.replace('w=1920', 'w=700')}" alt="Playa de arena blanca y agua turquesa en Maldivas" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Nivel 2 · Profundidad</span><h3>Maldivas, isla local</h3><p>Para buceadores y no buceadores.</p><span class="card__more">Ver</span></div>
      </a>
      <div class="card reveal" style="display:flex;flex-direction:column;justify-content:center;text-align:center">
        <h3>Más niveles próximamente</h3><p>¿Tienes un destino en mente? Cuéntanoslo.</p><a class="btn btn--outline btn--sm" href="/contacto">Escríbenos</a>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow reveal">
    <h2 class="center">Niveles de realidad</h2>
    <p class="center">Dividimos las experiencias en función de:</p>
    <div class="grid grid--3" style="margin-top:1.5rem">
      <div class="card"><h3>Grado de aislamiento</h3><p>Transiciones logísticas, horas de desplazamiento, número de vuelos.</p></div>
      <div class="card"><h3>Grado de infraestructura</h3><p>Acceso a servicios básicos como electricidad continua, cobertura móvil / wifi, hospital próximo, necesidad de planificación avanzada...</p></div>
      <div class="card"><h3>Inversión y compromiso</h3><p>Presupuesto medio, días mínimos necesarios, tiempo de planificación.</p></div>
    </div>
  </div>
</section>
'''
add("/experiencias-de-realidad", "experiencias-de-realidad.html", "Experiencias de buceo, cursos y viajes · ImmerseBeyond",
    "Salidas de buceo en España, cursos PADI y viajes de buceo por el mundo, diseñados como experiencias de inmersión con sentido.",
    exper, crumbs=[("/experiencias-de-realidad", "Experiencias de realidad")])

# ================================================================ ESPAÑA / TOSSA
faq_espana = [
    ("¿Cuándo son las salidas de buceo en Tossa de Mar?",
     "Organizamos viajes de buceo a Tossa de Mar de mayo a septiembre. Consulta fechas, número de días y plan de buceo a realizar."),
    ("¿Se bucea desde playa o desde barco?",
     "De las dos maneras: hay salidas desde playa y salidas desde barco, según el plan de buceo de cada viaje."),
    ("¿Qué titulación necesito?",
     "Para las salidas necesitas titulación de buceo y seguro de buceo válido. Si todavía no buceas, empieza por un bautizo o un curso de iniciación."),
    ("¿Cómo reservo?",
     "Escríbenos desde el formulario de contacto o a info@immersebeyond.com y te confirmamos disponibilidad por correo."),
]


def faq_html(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + "</div>"


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


espana = f'''
<section class="scene scene--hero">
  {bg_video(MK(1954), MAR_CALMA, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Tossa de Mar · Costa Brava</span>
    <h1>Salidas de buceo en Tossa de Mar</h1>
    <p class="lead">Viajes de buceo a Tossa de Mar de mayo a septiembre. Salidas desde playa y desde barco.</p>
    <ul class="facts"><li>Mayo – septiembre</li><li>Desde playa y barco</li><li>Plan de buceo a medida</li></ul>
    <div class="btn-row"><a class="btn btn--solid" href="/contacto">Pedir info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Bucear en la Costa Brava</h2>
    <p>La Costa Brava es donde empezó todo: la historia de ImmerseBeyond nace en un centro de buceo de esta costa. En Tossa de Mar buceamos con un plan pensado para el nivel de cada persona.</p>
    <p>Consulta fechas, número de días y plan de buceo a realizar: preparamos cada viaje contigo antes de salir.</p>
    <h2>Cómo es una salida</h2>
    <ol class="steps" style="margin-top:1rem">
      <li><h3>Plan</h3><p>Hablamos contigo de tu nivel y de lo que quieres vivir, y fijamos fechas y número de inmersiones.</p></li>
      <li><h3>Briefing</h3><p>Antes de cada inmersión repasamos el punto de buceo, la seguridad y lo que vamos a observar.</p></li>
      <li><h3>Al agua</h3><p>Entramos desde playa o desde barco y buceamos sin prisa, con presencia.</p></li>
    </ol>
    <h2>Preguntas frecuentes</h2>
    {faq_html(faq_espana)}
  </div>
</section>
<section class="scene">
  {bg_img(FOTO['barco'], 'Instructor de buceo a bordo de una embarcación de buceo')}
  <div class="scene__inner reveal"><h2>¿Bajamos?</h2><p class="lead">Cuéntanos qué días te vienen bien.</p><a class="btn btn--solid" href="/contacto">Reserva ya</a></div>
</section>
'''
add("/espana", "espana.html", "Buceo en Tossa de Mar (Costa Brava) · ImmerseBeyond",
    "Inmersiones desde playa y barco en Tossa de Mar de mayo a septiembre. Plan de buceo a medida. Consulta fechas y reserva.",
    espana, crumbs=[("/experiencias-de-realidad", "Experiencias"), ("/espana", "Tossa de Mar")],
    extra_ld=[faq_ld(faq_espana)])

# ================================================================ FORMACIONES
cursos = [
    ("Iníciate", "Iníciate en el mundo del buceo ya: tu primer curso para obtener la titulación de buceador."),
    ("Mejora tu nivel", "Mejora tu nivel con cualquier curso o especialidad."),
    ("Hazte profesional", "¡Hazte profesional! Cursos de instructores y Divemasters."),
]
course_ld = [{"@type": "Course", "name": f"Formación de buceo: {n}", "description": d, "inLanguage": "es",
              "provider": {"@id": SITE + "/#organizacion"}} for n, d in cursos]
formaciones = f'''
<section class="scene scene--hero">
  {bg_video(MK(32286), OLAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Cursos PADI</span>
    <h1>Formaciones de buceo</h1>
    <p class="lead">¡Formación de buceo de <strong>cero</strong> a <strong>pro</strong>!</p>
    <p>Contamos con un <strong>PADI Course Director</strong>, instructores y centros de buceo aliados donde realizar nuestras actividades.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/contacto">¡Reserva ya!</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2 class="center reveal">¿En qué punto estás?</h2>
    <div class="grid grid--3" style="margin-top:2rem">
      {"".join(f'<div class="card reveal"><h3>{i+1}. {n}</h3><p>{d}</p></div>' for i, (n, d) in enumerate(cursos))}
    </div>
    <p class="center reveal" style="margin-top:2rem">¡Cualquier <strong>curso</strong>, <strong>recreativo</strong> o <strong>técnico</strong>, a un <strong>click</strong> de distancia!</p>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">Tu curso, paso a paso</h2>
    <ol class="steps" style="margin-top:2rem">
      <li class="reveal"><h3>Tu curso a un click</h3><p>Escríbenos y elegimos juntos el curso que encaja contigo.</p></li>
      <li class="reveal"><h3>Teoría digital y a tu ritmo</h3><p>¡Adquiere los conocimientos necesarios de manera digital, desde casa y a tu ritmo!</p></li>
      <li class="reveal"><h3>¡Al agua!</h3><p>Elige el centro de buceo ImmerseBeyond que prefieras y... ¡al agua!</p></li>
    </ol>
    <div class="gallery">
      <figure class="reveal"><img src="{FOTO['briefing_costa'].replace('w=1200', 'w=700')}" alt="Instructor y alumno revisando el equipo de buceo junto al mar" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['briefing_grupo'].replace('w=1200', 'w=700')}" alt="Instructor dando una explicación a un grupo de alumnos de buceo" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['fotosub'].replace('w=1200', 'w=700')}" alt="Buceador con cámara fotografiando un arrecife de coral" loading="lazy" decoding="async"></figure>
    </div>
    <div class="center"><a class="btn btn--solid" href="/contacto">¡Al agua!</a></div>
  </div>
</section>
'''
add("/formaciones", "formaciones.html", "Cursos de buceo PADI en la Costa Brava · ImmerseBeyond",
    "Cursos de buceo de cero a profesional: iniciación, especialidades, Divemaster e instructor con un PADI Course Director. Teoría digital y prácticas en el mar.",
    formaciones, crumbs=[("/experiencias-de-realidad", "Experiencias"), ("/formaciones", "Formaciones")],
    extra_ld=course_ld)

# ================================================================ PRIMERA VEZ
faq_pv = [
    ("Me da respeto el agua.", "Perfecto. Empezamos donde haces pie y a tu ritmo."),
    ("No sé si sabré respirar.", "Se aprende en tierra. Dos minutos y lo tienes."),
    ("¿Y si me agobio?", "Señal, paramos, arriba y volvemos cuando quieras. Sin presión."),
    ("¿Es peligroso?", "Es seguro cuando se hace bien. Aquí se hace bien."),
    ("No estoy en forma.", "No hace falta. Es control y calma, no fuerza."),
]
pv = f'''
<section class="scene scene--hero">
  {bg_video(MK(1280), MAR_CALMA, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Bautizo de buceo · Primera vez</span>
    <h1>Respira, flota, siente.</h1>
    <p class="lead"><strong>Eso es bucear.</strong></p>
    <p>No es épico. Es sencillo. Te pones un equipo, respiras normal y flotas sin esfuerzo. Bajas unos metros y el ruido del mundo se apaga. Fin.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/contacto">¡Quiero probar!</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>¿Por qué te va a gustar?</h2>
    <ul>
      <li><strong>Poco esfuerzo.</strong> El chaleco te sostiene. Te mueves despacio.</li>
      <li><strong>Seguro.</strong> Protocolos claros, equipo probado y un instructor pegado a ti. Sin improvisaciones.</li>
      <li><strong>Calma mental real.</strong> Silencio, respiración lenta y foco. Dopamina de la buena: presencia, logro, conexión.</li>
      <li><strong>Conexión con la naturaleza.</strong> Peces, corales y un azul que te recuerda que hay vida más allá de la que conocemos.</li>
      <li><strong>Para gente normal.</strong> No hace falta ser atleta ni “valiente”. Solo seguir las indicaciones y querer probar.</li>
    </ul>
    <h2>Lo que te llevas en una sola inmersión</h2>
    <ul>
      <li>La cabeza limpia.</li>
      <li>La sensación de <em>“¿por qué no lo probé antes?”</em></li>
      <li>Un recuerdo que no te cabe en el carrete.</li>
      <li>Ganas de volver abajo.</li>
    </ul>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">¿Cómo funciona la primera vez?</h2>
    <ol class="steps" style="margin-top:2rem">
      <li class="reveal"><h3>Te explicamos</h3><p>Lo necesario: seguridad, señales...</p></li>
      <li class="reveal"><h3>Prueba en agua tranquila</h3><p>Piscina u orilla del mar, siempre acompañado.</p></li>
      <li class="reveal"><h3>Paseo submarino</h3><p>A poca profundidad. Respiras, flotas y te diviertes.</p></li>
    </ol>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow reveal">
    <h2 class="center">Dudas típicas (y respuestas cortas)</h2>
    {faq_html([(f"“{q}”", a) for q, a in faq_pv])}
  </div>
</section>
<section class="scene">
  {bg_img(FOTO['descenso'], 'Buceador flotando en el azul bajo la superficie')}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Lo único que tienes que hacer</h2>
    <p class="lead">Respirar por la boca y mirar alrededor. Nosotros nos encargamos del resto.</p>
    <p><strong>Bucear no es para unos pocos. Es para quien lo prueba.</strong></p>
    <a class="btn btn--solid" href="/contacto">Bucea seguro</a>
  </div>
</section>
'''
add("/primera-vez", "primera-vez.html", "Bautizo de buceo: tu primera vez · ImmerseBeyond",
    "Prueba a bucear por primera vez con instructor, en agua tranquila y sin experiencia previa. Te explicamos todo paso a paso. Respira, flota, siente.",
    pv, crumbs=[("/experiencias-de-realidad", "Experiencias"), ("/primera-vez", "Bautizo de buceo")],
    extra_ld=[faq_ld(faq_pv)])

# ================================================================ EGIPTO
especies = [("Tortuga", "Carey, verde..."), ("Delfín", "Spinner dolphin"),
            ("Tiburón martillo", "Sphyrna lewini"), ("Tiburón punta blanca oceánico", "Carcharhinus longimanus"),
            ("Dugongo", "Dugong dugon"), ("Pez payaso", "Amphiprion bicinctus"),
            ("Raya águila", "Aetobatus narinari"), ("Arrecifes de coral", "Coral duro y blando")]
viaje_ld = {"@type": "TouristTrip", "name": "Mar Rojo — Las Joyas del Sur (vida a bordo)",
            "description": "Semana de buceo en vida a bordo por el sur del Mar Rojo: Daedalus Reef, Fury Shoals y Elphinstone Reef. Nivel mínimo Advanced (20 inmersiones).",
            "touristType": "Buceadores con nivel Advanced", "inLanguage": "es",
            "itinerary": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": n}}
                for i, n in enumerate(["Daedalus Reef", "Fury Shoals", "Elphinstone Reef"])]},
            "provider": {"@id": SITE + "/#organizacion"}}
egipto = f'''
<section class="scene scene--hero">
  {bg_video(MK(44868), ARRECIFE, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Egipto · Mar Rojo</span>
    <h1>Las Joyas del Sur</h1>
    <p class="lead">Viaje de buceo en vida a bordo por el sur del Mar Rojo.</p>
    <ul class="facts"><li>8 días y 7 noches</li><li>Del 12 al 19 de septiembre</li><li>Edición 2027: consultar</li><li>Nivel mínimo: Advanced (20 inmersiones)</li></ul>
    <div class="btn-row"><a class="btn btn--solid" href="/contacto">Solicitar info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Descripción</h2>
    <p>¡Del 12 al 19 de septiembre acompáñanos a disfrutar de una semana de buceo en el <strong>Mar Rojo</strong> de <strong>Egipto</strong>!</p>
    <p>Durante 8 días y 7 noches el barco JP MARINE será nuestro hogar. Una ocasión perfecta para reconectar con la naturaleza y contigo mismo. Sumérgete en las aguas del Mar Rojo en esta expedición que recorrerá algunos de los lugares más emblemáticos. Bienvenidos a <strong>Mar Rojo — Las Joyas del Sur</strong>.</p>
    <h2>Puntos de buceo</h2>
    <h3>Daedalus Reef</h3>
    <p>El emblemático <strong>faro</strong> en medio del océano. Un arrecife que se eleva desde 500 metros hasta la superficie. Corrientes, grandes pelágicos y encuentros que te recuerdan lo pequeños que somos… y lo vivo que está el mar.</p>
    <h3>Fury Shoals</h3>
    <p>Un sistema de <strong>arrecifes</strong> lleno de contraste: jardines de coral, luz, calma y una biodiversidad cercana que invita a observar sin prisa.</p>
    <h3>Elphinstone Reef</h3>
    <p>Una <strong>catedral submarina</strong>. Vertical, imponente, profunda. Un sitio que no se bucea solo con técnica: se bucea con presencia.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1702381964715-dcb5667a92f1', 700)}" alt="Tiburón nadando en el Mar Rojo" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1633205719979-e47958ff6d93', 700)}" alt="Arrecife de coral con gorgonia en el Mar Rojo" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1651247515420-2625b7724546', 700)}" alt="Banco de peces nadando junto al arrecife" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">Vida marina y posibles avistamientos</h2>
    <ul class="species reveal" style="margin-top:2rem">{"".join(f"<li><strong>{a}</strong><em>{b}</em></li>" for a, b in especies)}</ul>
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1533787896899-91b040188f57', 700)}" alt="Tortuga marina nadando" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1651871979877-7afef92792c4', 700)}" alt="Dos delfines nadando bajo el agua" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1706957776397-d5ba3576277a', 700)}" alt="Manta nadando en aguas azules" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="scene">
  {bg_video(MK(4406), OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Compromiso con el lugar que visitamos</h2>
    <p>Durante todo el viaje se pondrá en valor la importancia de buenas prácticas tanto dentro como fuera del agua, tratando de aportar otra visión del ecosistema que visitamos y entender las circunstancias del lugar.</p>
    <p class="lead">Si quieres toda la <strong>información, contáctanos</strong>. ¡Comenzamos la inmersión!</p>
    <a class="btn btn--solid" href="/contacto">Reserva aquí</a>
  </div>
</section>
'''
add("/egipto", "egipto.html", "Viaje de buceo al Mar Rojo en vida a bordo · ImmerseBeyond",
    "8 días a bordo por Daedalus, Elphinstone y Fury Shoals: tiburones martillo, oceánicos y dugongos. Nivel Advanced. Plazas limitadas, consulta fechas.",
    egipto, crumbs=[("/experiencias-de-realidad", "Experiencias"), ("/egipto", "Mar Rojo")], extra_ld=[viaje_ld])

# ================================================================ MALDIVAS
maldivas = f'''
<section class="scene scene--hero scene--light">
  {bg_video(MK(44392), PLAYA_MALDIVAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Maldivas · Omadhoo</span>
    <h1>Vida en isla local</h1>
    <p class="lead">Una experiencia para buceadores y no buceadores.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/contacto">Solicitar info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Descripción</h2>
    <p>Maldivas es uno de esos lugares donde el mar deja de ser paisaje y empieza a ser sistema.</p>
    <p>El archipiélago se extiende a lo largo del océano Índico formando miles de islas coralinas, rodeadas por aguas cálidas y una de las biodiversidades marinas más ricas del planeta.</p>
    <p>Pero esta experiencia no se limita al buceo ni al paisaje.</p>
    <p>En ImmerseBeyond viajamos a Maldivas para observar cómo cambia nuestra relación con el entorno cuando el océano se convierte en el centro de la vida cotidiana.</p>
    <p>Aquí el ritmo es distinto. Las distancias se recorren en barco. Las mareas marcan el día. La vida local sigue otra lógica. Y el mar está presente en todo.</p>
    <h2>Sumérgete en la auténtica experiencia maldiva</h2>
    <p>No necesitas ser buceador para formar parte de la experiencia. Puedes vivir Maldivas de muchas maneras: buceando, haciendo snorkel, explorando la isla y observando la vida local...</p>
    <p>El objetivo no es acumular actividades. Es habitar el lugar.</p>
    <h2>El océano como aula</h2>
    <p>El sur del Ari Atoll es uno de los lugares más conocidos del mundo para observar grandes especies. Durante el viaje exploraremos este ecosistema con respeto y curiosidad. Podremos encontrarnos con: tiburón ballena, mantas oceánicas, arrecifes coralinos llenos de vida, grandes bancos de peces tropicales...</p>
    <p>Pero más allá del encuentro con estas especies, el objetivo es aprender a observar el océano con otra mirada. Entender sus equilibrios. Comprender cómo funciona un arrecife. Y reconocer el lugar que ocupamos dentro de ese sistema.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1607849989943-ce7e68a11ff0', 700)}" alt="Barco blanco en aguas turquesas de Maldivas" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1666845992003-adaa79a59bf8', 700)}" alt="Tortuga marina nadando en el océano Índico" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1637666931254-d5ca20143284', 700)}" alt="Camino de arena entre palmeras en una isla local maldiva" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Cómo se vive la experiencia</h2>
    <p>Las jornadas se organizan alrededor del mar y la vida en la isla.</p>
    <h3>Por la mañana</h3>
    <p>Después del desayuno, cada persona puede elegir cómo explorar el entorno: buceo (inmersiones guiadas en algunos de los arrecifes más ricos del Ari Atoll), snorkel (recorridos guiados en busca de mantas, tortugas o tiburón ballena), exploración tranquila (playa, paseos por la isla, vida local o deportes acuáticos).</p>
    <h3>Por la tarde</h3>
    <p>Las actividades continúan fuera del agua: paseo por la isla local de Omadhoo, búsqueda de delfines al atardecer, excursiones a bancos de arena, gastronomía local maldiva.</p>
    <p>Cada momento forma parte de la experiencia.</p>
    <h2>Maldivas más allá del paraíso</h2>
    <p>La imagen de Maldivas suele estar asociada al lujo y los resorts. Pero existe otra forma de vivir este archipiélago. Más cercana. Más sencilla. Más conectada con la cultura local. En esta experiencia conviviremos con el ritmo real de la isla. Con los pies descalzos. Con el mar siempre cerca.</p>
    <h2>Una invitación a profundizar</h2>
    <p>Maldivas forma parte del <strong>Nivel 2 — Profundidad</strong> dentro de las <a href="/experiencias-de-realidad">Experiencias de Realidad</a>. Aquí el viaje ya implica una mayor distancia respecto al entorno habitual. El contexto cambia. La naturaleza empieza a dominar. Y el océano se convierte en el hilo conductor de la experiencia.</p>
    <p><strong>No se trata de ir más lejos. Se trata de mirar más profundo.</strong></p>
  </div>
</section>
<section class="scene">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Compromiso con el lugar que visitamos</h2>
    <p>Durante todo el viaje se pondrá en valor la importancia de buenas prácticas tanto dentro como fuera del agua, tratando de aportar otra visión del ecosistema que visitamos y entender las circunstancias del lugar.</p>
    <p class="lead">Si quieres toda la <strong>información, contáctanos</strong>. ¡Comenzamos la inmersión!</p>
    <a class="btn btn--solid" href="/contacto">Reserva aquí</a>
  </div>
</section>
'''
add("/maldivas", "maldivas.html", "Maldivas en isla local: buceo y snorkel · ImmerseBeyond",
    "Vive Maldivas en la isla local de Omadhoo: buceo y snorkel en el sur del Ari Atoll con tiburón ballena y mantas. Para buceadores y no buceadores.",
    maldivas, crumbs=[("/experiencias-de-realidad", "Experiencias"), ("/maldivas", "Maldivas")],
    extra_ld=[{"@type": "TouristTrip", "name": "Maldivas — Vida en isla local (Omadhoo)",
               "description": "Experiencia de buceo, snorkel y vida local en la isla de Omadhoo, sur del Ari Atoll.",
               "touristType": ["Buceadores", "No buceadores"], "inLanguage": "es",
               "provider": {"@id": SITE + "/#organizacion"}}])

# ================================================================ SOBRE NOSOTROS
sobre = f'''
<section class="scene scene--hero">
  {bg_video(MK(4291), BANCO_PECES, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Un viaje de realidad, la tuya</span>
    <h1>Sobre nosotros</h1>
    <p class="lead">ImmerseBeyond es una forma distinta de mirar la realidad.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Qué es ImmerseBeyond</h2>
    <p>ImmerseBeyond es una forma distinta de mirar la realidad. Un proyecto que trabaja la relación entre el ser humano y el mundo que habita.</p>
    <p>Creemos que muchos de los problemas actuales —personales, sociales y ambientales— no nacen solo de lo que hacemos, sino de cómo nos relacionamos con la realidad: con nosotros mismos, con los demás y con la naturaleza.</p>
    <p>Cuando una persona no se siente parte del mundo, no lo cuida. Cuando no se siente parte de su propia vida, la vive en piloto automático.</p>
    <p>En ImmerseBeyond utilizamos experiencias reales —especialmente el buceo y el contacto con la naturaleza— como herramientas para volver a sentir pertenencia, presencia y responsabilidad.</p>
    <p>No desde la teoría vacía. Desde la experiencia vivida. No prometemos cambiarte la vida. Te invitamos a habitarla de otra manera.</p>

    <h2>Por qué existe ImmerseBeyond</h2>
    <p>Vivimos en una época de hiperconexión digital y desconexión real. Más información que nunca, pero menos presencia. Más estímulos que nunca, pero menos sentido.</p>
    <p>ImmerseBeyond nace de una pregunta sencilla:</p>
    <p class="lead"><strong>¿Qué pasaría si en lugar de separarnos de la realidad, aprendiéramos a relacionarnos mejor con ella?</strong></p>
    <p>Nuestro trabajo se apoya en tres pilares:</p>
  </div>
  <div class="wrap">
    <ol class="steps" style="margin-top:1.5rem">
      <li class="reveal"><h3>Realidad</h3><p>No hablamos de ideas abstractas, sino de vida cotidiana: cómo pensamos, cómo reaccionamos, cómo nos vinculamos y cómo tomamos decisiones.</p></li>
      <li class="reveal"><h3>Experiencia</h3><p>Creemos que la consciencia no se aprende solo leyendo. Se entrena viviendo: respirando distinto, bajando el ritmo, saliendo del ruido y entrando en contacto con entornos reales.</p></li>
      <li class="reveal"><h3>Integración</h3><p>No buscamos evasión ni escapismo. Todo lo que se vive en ImmerseBeyond está pensado para volver a tu vida con más claridad, coherencia y responsabilidad.</p></li>
    </ol>
  </div>
</section>

<section class="band band--abismo" aria-labelledby="quien">
  <div class="wrap">
    <div class="media">
      <div class="media__video reveal">
        <video controls playsinline preload="none" poster="{Z('img_0687-ALp20NnaV2i0z7Ka.jpg', 1200)}" data-src="{MK(12816)}" aria-label="Vídeo: inmersión a través de un arrecife de coral">
          <track kind="captions" srclang="es" label="Sin diálogo" src="/assets/video/sin-dialogo.vtt" default>
        </video>
      </div>
      <div class="media__text reveal">
        <span class="kicker">Quién hay detrás</span>
        <h2 id="quien">Román García Zamora</h2>
        <p><strong>Fundador de ImmerseBeyond · Instructor de buceo</strong></p>
        <p>Mi nombre es Román y soy instructor de buceo y creador de ImmerseBeyond. He pasado gran parte de mi vida en el mar. Primero como buceador, luego como instructor, viajando por distintos países y conociendo realidades muy diferentes.</p>
        <p>Con el tiempo me di cuenta de algo que cambió mi manera de ver el mundo: el buceo no solo transformaba a las personas técnicamente, también las transformaba humanamente.</p>
        <div class="links">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}<span><strong>Sígueme en Instagram</strong><small>@immersebeyond · inmersiones, viajes y formación</small></span></a>
          <a href="{REEL}" target="_blank" rel="noopener">{ICON_PLAY}<span><strong>Ver vídeo en Instagram</strong><small>Reel de ImmerseBeyond</small></span></a>
        </div>
      </div>
    </div>
  </div>
  <div class="wrap wrap--narrow prose reveal" style="margin-top:3.5rem">
    <p>Las veía más presentes, humildes, más conectadas con la naturaleza, más conscientes de su lugar en el mundo. Y entendí que eso que ocurría bajo el agua tenía mucho que ver con lo que nos falta fuera de ella.</p>
    <p>ImmerseBeyond nace de ahí: de unir mi experiencia en el mar con una búsqueda personal más profunda sobre la consciencia, la responsabilidad y la manera en la que habitamos nuestra vida.</p>
    <p>No hablo desde un pedestal. Hablo desde el camino recorrido, desde mis propias crisis, preguntas y aprendizajes. No me interesa crear seguidores. Me interesa crear personas más presentes, más libres y más responsables.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{FOTO['equipo'].replace('w=1200', 'w=700')}" alt="Instructor de ImmerseBeyond preparando su equipo de buceo" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['selfie'].replace('w=1200', 'w=700')}" alt="Buceador bajo el agua con máscara y regulador" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['barco'].replace('w=1200', 'w=700')}" alt="Instructor de buceo a bordo de una embarcación" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>

<section class="scene scene--deep">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <span class="kicker">El origen de todo...</span>
    <h2>Todo el mundo tiene un lugar como refugio...</h2>
    <div class="quote">
      <p>El mío desde pequeño fue el <strong>mar</strong>.</p>
      <p>Mis padres tenían un <strong>centro de buceo</strong> en la Costa Brava, y prácticamente aprendí a respirar bajo el agua antes que a atarme los cordones.</p>
      <p>Mi padre me hablaba de <strong>mares lejanos</strong> llenos de vida. Mi madre me enseñaba a <strong>cuidar</strong>, <strong>conservar</strong> y soñar con dejar un <strong>mundo mejor</strong>.</p>
      <p>Con ellos entendí que el mar no es solo <strong>aventura</strong>, también es <strong>respeto</strong>, <strong>responsabilidad</strong> y <strong>pertenencia</strong> a algo <strong>más grande</strong>.</p>
      <p>Pero al crecer cambié el <strong>azul por la rutina de la ciudad.</strong> Poco a poco me fui <strong>alejando</strong> de esa <strong>conexión</strong> con la naturaleza, con la realidad. Acabé mis estudios sin saber bien <strong>quién era</strong>, <strong>qué quería</strong> realmente en mi vida o a qué dedicarme.</p>
      <p>Hasta que me <strong>sumergí en mi mente</strong> y me encontré a mí mismo. Reconecté con una parte muy profunda de mí, el buceo. Aquel lugar seguro de la infancia volvía a darme <strong>paz</strong>. Una herramienta perfecta para salir del ruido y el estrés de una forma de vivir que no me llenaba...</p>
      <p>En ese momento lo tuve claro. Me convertí en <strong>instructor</strong> y empecé a pensar cómo podía mostrar al mundo la sensación de sentirte conectado a <strong>lo que eres y lo que haces</strong>...</p>
      <p>Y así nace este proyecto. ImmerseBeyond no es solo mi historia, es una invitación para que cada persona busque su manera de habitar el mundo. La realidad. La <strong>mía</strong> y también la <strong>tuya</strong>.</p>
    </div>
    <p class="signature">Bienvenido.<br>Román.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Qué no es ImmerseBeyond</h2>
    <p>Para que quede claro desde el principio:</p>
    <ul><li>No somos turismo de consumo rápido.</li><li>No vendemos fórmulas mágicas.</li><li>No somos un proyecto espiritual.</li></ul>
    <p>Somos un proyecto realista para personas reales que quieren vivir con más consciencia sin dejar de pisar suelo.</p>
    <h2>Nuestra visión</h2>
    <p>Creemos que el verdadero cambio no empieza salvando el mundo, sino volviendo a sentirnos parte de él.</p>
    <p>Cuando una persona se siente parte: cuida más, escucha más, consume menos por inercia, vive con más coherencia.</p>
    <p>ImmerseBeyond existe para eso: acompañar a las personas a sumergirse en la realidad y volver a habitar su vida con más consciencia, pertenencia y responsabilidad.</p>
  </div>
</section>

<section class="scene">
  {bg_video(MK(4465), BANCO_PECES)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Método transformación inmersiva</h2>
    <p class="lead">Inmersión · Conexión · Transformación</p>
    <p>Conectar contigo mismo a través de la naturaleza es usar el entorno natural como un espejo. Cuando te sumerges en la naturaleza, te alejas del ruido diario y puedes escucharte con más claridad.</p>
    <p>A la inversa, cuando estás plenamente presente, te sientes parte de algo más grande. La naturaleza te ayuda a conocerte. Y cuando sucede... reconoces tu conexión con la naturaleza.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/experiencias-de-realidad">Ver experiencias</a><a class="btn btn--solid" href="/contacto">Reserva ya</a></div>
  </div>
</section>
'''
add("/sobre-nosotros", "sobre-nosotros.html", "Quiénes somos · ImmerseBeyond, buceo con sentido",
    "Román García Zamora, instructor de buceo criado en un centro de buceo de la Costa Brava, creó ImmerseBeyond para reconectar con el mar.",
    sobre, crumbs=[("/sobre-nosotros", "Sobre nosotros")],
    extra_ld=[{"@type": "AboutPage", "url": SITE + "/sobre-nosotros", "name": "Sobre ImmerseBeyond",
               "about": {"@id": SITE + "/#organizacion"},
               "mainEntity": {"@type": "Person", "name": "Román García Zamora", "jobTitle": "Instructor de buceo",
                              "worksFor": {"@id": SITE + "/#organizacion"}, "sameAs": [INSTAGRAM]}}])

# ================================================================ CONTACTO
contacto = f'''
<section class="scene scene--hero">
  {bg_video(MK(186), OLAS, first=True)}
  <div class="scene__inner">
    <span class="kicker">Reserva o haz una consulta ahora</span>
    <h1>Contacto y reservas</h1>
    <p class="lead">Cuéntanos qué te gustaría vivir y te respondemos por correo con fechas y disponibilidad.</p>
    <form class="form reveal" id="form-reserva" method="post" name="reserva" data-netlify="true" netlify-honeypot="empresa">
      <input type="hidden" name="form-name" value="reserva">
      <p class="sr-only"><label>No rellenar: <input name="empresa" tabindex="-1" autocomplete="off"></label></p>
      <div><label for="f-nombre">Nombre completo *</label><input id="f-nombre" name="nombre" autocomplete="name" required></div>
      <div class="grid grid--2" style="gap:1.1rem">
        <div><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div><label for="f-tel">Teléfono (opcional)</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel"></div>
      </div>
      <div><label for="f-tipo">Tipo de reserva / consulta *</label>
        <select id="f-tipo" name="tipo" required>
          <option value="">Elige una opción</option>
          <option>Bautizo de buceo (primera vez)</option>
          <option>Formación de buceo</option>
          <option>Salidas de buceo España (Tossa de Mar)</option>
          <option>Viaje: Mar Rojo, Egipto</option>
          <option>Viaje: Maldivas</option>
          <option>Otra consulta</option>
        </select></div>
      <div><label for="f-msg">Reserva / consulta *</label><textarea id="f-msg" name="mensaje" required placeholder="Fechas, número de personas, nivel de buceo..."></textarea></div>
      <label class="form__check"><input type="checkbox" name="privacidad" required> <span>He leído y acepto la <a href="/politica-de-privacidad">política de privacidad</a> *</span></label>
      <p class="form__note">Responsable: Román García Zamora (ImmerseBeyond). Finalidad: responder a tu solicitud. Puedes ejercer tus derechos en {EMAIL}.</p>
      <button class="btn btn--solid" type="submit">Enviar</button>
      <p class="form__status" role="status" aria-live="polite"></p>
    </form>
    <p style="margin-top:1.5rem">¿Prefieres el correo? Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> o por <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>.</p>
  </div>
</section>
'''
add("/contacto", "contacto.html", "Contacto y reservas · ImmerseBeyond",
    "Reserva un bautizo, un curso de buceo, una salida en Tossa de Mar o un viaje al Mar Rojo o Maldivas. Escríbenos y te respondemos con fechas.",
    contacto, crumbs=[("/contacto", "Contacto")],
    extra_ld=[{"@type": "ContactPage", "url": SITE + "/contacto", "about": {"@id": SITE + "/#organizacion"}}])


# ================================================================ LEGALES (texto original)
def legal(path, fname, h1, title, desc, html):
    body = f'''<section class="legal"><div class="prose"><h1>{h1}</h1>{html}</div></section>'''
    add(path, fname, title, desc, body, crumbs=[(path, h1)])


legal("/aviso-legal", "aviso-legal.html", "Aviso legal", "Aviso legal · ImmerseBeyond",
      "Aviso legal del sitio web de ImmerseBeyond: titular, condiciones de uso, propiedad intelectual y responsabilidad.", f'''
<h2>Titular: Román García Zamora (ImmerseBeyond)</h2>
<p>Domicilio: Calle Felipe Coscolla Nº 1, 3ºC, Huesca.</p>
<p>Correo electrónico: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Web: <a href="{SITE}">www.immersebeyond.com</a></p>
<h2>Objeto</h2>
<p>El presente aviso legal regula el uso del sitio web <a href="{SITE}">www.immersebeyond.com</a>, cuyo titular es Román García Zamora (en adelante, “ImmerseBeyond”).</p>
<h2>Condiciones de uso</h2>
<p>El acceso y uso de esta web atribuye la condición de usuario e implica la aceptación de estas condiciones de uso. El usuario se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para actividades ilícitas o contrarias a la buena fe.</p>
<h2>Propiedad intelectual e industrial</h2>
<p>Todos los contenidos de la web, incluidos textos, imágenes, logotipos y diseños, son propiedad de ImmerseBeyond o de terceros que han autorizado su uso. Queda prohibida su reproducción sin consentimiento expreso.</p>
<h2>Responsabilidad</h2>
<p>ImmerseBeyond no se hace responsable del mal uso que los usuarios realicen de los contenidos publicados ni de la información de terceros enlazada desde esta web.</p>''')

legal("/politica-de-privacidad", "politica-de-privacidad.html", "Política de privacidad", "Política de privacidad · ImmerseBeyond",
      "Cómo trata ImmerseBeyond tus datos personales: responsable, finalidad, conservación, legitimación y derechos.", f'''
<p class="lead">En ImmerseBeyond nos tomamos muy en serio la protección de tus datos personales.</p>
<p>Responsable del tratamiento: Román García Zamora (ImmerseBeyond)</p>
<p>Correo de contacto: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Finalidad</h2>
<p>Los datos que recogemos a través de formularios o correos electrónicos se utilizan únicamente para:</p>
<ul><li>Responder a solicitudes de información sobre nuestros cursos y viajes.</li><li>Enviar comunicaciones relacionadas con ImmerseBeyond si el usuario lo autoriza expresamente.</li></ul>
<h2>Conservación</h2>
<p>Los datos se conservarán mientras exista relación comercial o el usuario no solicite su supresión.</p>
<h2>Legitimación</h2>
<p>El tratamiento de tus datos se basa en tu consentimiento al rellenar un formulario o enviarnos un correo.</p>
<h2>Destinatarios</h2>
<p>No se cederán datos a terceros salvo obligación legal.</p>
<h2>Derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, limitación y oposición enviando un correo a <a href="mailto:{EMAIL}">{EMAIL}</a> con el asunto “Protección de datos”.</p>''')

legal("/politica-de-cookies", "politica-de-cookies.html", "Política de cookies", "Política de cookies · ImmerseBeyond",
      "Qué cookies utiliza la web de ImmerseBeyond y cómo puedes configurarlas o desactivarlas.", f'''
<h2>¿Qué son las cookies?</h2>
<p>Son pequeños archivos que se instalan en tu navegador cuando visitas nuestra web y que permiten reconocer tus preferencias.</p>
<h2>¿Qué cookies utilizamos?</h2>
<ul><li>Cookies técnicas: necesarias para el funcionamiento básico de la web.</li>
<li>Cookies de análisis: como Google Analytics, que nos ayudan a entender cómo se utiliza la web y mejorar la experiencia del usuario.</li>
<li>Cookies de terceros: pueden instalarse por servicios externos como vídeos de YouTube o botones de redes sociales.</li></ul>
<h2>¿Cómo puedes desactivarlas?</h2>
<p>Puedes configurar o rechazar las cookies accediendo a la configuración de tu navegador. Ten en cuenta que deshabilitarlas puede afectar al funcionamiento de la web.</p>
<p>Al navegar por <a href="{SITE}">www.immersebeyond.com</a> aceptas el uso de cookies en las condiciones descritas en esta política.</p>''')

legal("/condiciones-de-reserva", "condiciones-de-reserva.html", "Condiciones de reserva", "Condiciones de reserva · ImmerseBeyond",
      "Condiciones de reserva de ImmerseBeyond: proceso de reserva, actividades de buceo, responsabilidad, cancelaciones y seguros.", '''
<h2>1. Proceso de reserva</h2>
<ul><li>La solicitud de reserva se realiza mediante el formulario de la web o por contacto directo.</li>
<li>Una vez recibida, la plaza quedará <strong>sujeta a consulta y confirmación con el resort o centro colaborador</strong>.</li>
<li>Cada resort puede establecer sus propias condiciones de reserva y cancelación, que el cliente deberá aceptar al formalizar el pago.</li>
<li>ImmerseBeyond confirmará la aceptación de la reserva por correo electrónico.</li></ul>
<h2>2. Actividades de buceo</h2>
<ul><li>Todas las actividades de buceo incluidas en un viaje se realizan bajo la <strong>responsabilidad y logística directa del resort o centro de buceo colaborador</strong>.</li>
<li>ImmerseBeyond acompaña y guía la experiencia como facilitador, pero la seguridad y ejecución técnica de las inmersiones corresponde al resort o centro.</li>
<li>Es obligatorio que cada participante cuente con titulación y seguro de buceo válido.</li></ul>
<h2>3. Responsabilidad de ImmerseBeyond</h2>
<ul><li>ImmerseBeyond organiza y acompaña la experiencia en su dimensión formativa, introspectiva y de conexión personal.</li>
<li>No nos hacemos responsables de incidentes relacionados con vuelos, alojamientos externos, transporte local u operaciones de buceo gestionadas por terceros.</li>
<li>Nuestra responsabilidad se limita a los servicios expresamente contratados con ImmerseBeyond.</li></ul>
<h2>4. Cancelaciones y reembolsos</h2>
<ul><li>Las condiciones de cancelación y reembolso estarán sujetas a las <strong>políticas específicas de cada resort o centro colaborador</strong>.</li>
<li>ImmerseBeyond informará de dichas condiciones antes de confirmar la reserva.</li></ul>
<h2>5. Seguros</h2>
<ul><li>Cada participante debe disponer de:
  <ul><li><strong>Seguro de buceo</strong> válido.</li><li><strong>Seguro de viaje</strong> (recomendado) que cubra cancelaciones, emergencias médicas y repatriación.</li></ul></li>
<li>ImmerseBeyond no cubrirá gastos derivados de la falta de seguros.</li></ul>''')

# ================================================================ 404
add("/404", "404.html", "Página no encontrada · ImmerseBeyond",
    "La página que buscas no existe o se ha movido.", f'''
<section class="scene scene--hero">
  {bg_video(MK(1164), OLAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <h1>Esta página se ha perdido en el azul</h1>
    <p class="lead">Puede que se haya movido o que ya no exista.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/">Volver al inicio</a><a class="btn btn--solid" href="/experiencias-de-realidad">Ver experiencias</a></div>
  </div>
</section>''', noindex=True)


# ================================================================ escribir
def main():
    urls = []
    for path, fname, html, noindex in PAGES:
        (ROOT / fname).write_text(html, encoding="utf-8")
        if not noindex:
            urls.append(path)
    prio = {"/": "1.0", "/primera-vez": "0.9", "/espana": "0.9", "/formaciones": "0.9", "/egipto": "0.8",
            "/maldivas": "0.8", "/experiencias-de-realidad": "0.8", "/sobre-nosotros": "0.7", "/contacto": "0.7",
            "/realidad": "0.6"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{SITE}{u if u != '/' else '/'}</loc><lastmod>{FECHA}</lastmod>"
                  f"<priority>{prio.get(u, '0.3')}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    print(f"{len(PAGES)} páginas generadas, {len(urls)} en el sitemap")


if __name__ == "__main__":
    main()
