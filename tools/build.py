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
# Número de WhatsApp en formato internacional sin "+" ni espacios (p. ej. "34600000000").
# Mientras esté vacío no se muestra el botón flotante de WhatsApp.
WHATSAPP = ""


# ---------------------------------------------------------------- medios
def U(pid, w=1920):
    """Foto de Unsplash (las mismas que usa la web actual)."""
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=70"


def Z(fname, w=1200):
    """Foto propia de ImmerseBeyond alojada en el CDN actual de Hostinger."""
    return f"https://assets.zyrosite.com/cdn-cgi/image/format=auto,w={w}/m7VDBbo2QNCzlV5Y/{fname}"


# Vídeos reales de buceo de Pexels (licencia Pexels: uso comercial gratuito,
# un tercer valor opcional corrige el color de ese vídeo en el CSS;
# sin atribución obligatoria). Se eligieron solo grabaciones reales (no
# generadas por IA), con buceadores siempre que fue posible. Cada vídeo
# tiene una versión HD (1280×720) y otra ligera (640×360) para móvil.
PEXELS = {
    13949303: ("13949303-hd_1280_720_60fps", "13949303-sd_640_360_30fps"),  # buceadores descendiendo bajo el barco
    11466213: ("11466213-hd_1280_720_25fps", "11466213-sd_640_360_25fps"),  # rocas y arena en aguas someras
    14429580: ("14429580-hd_1280_720_60fps", "14429580-sd_640_360_30fps"),  # grupo de buceadores sobre el arrecife
    12866253: ("12866253-hd_1280_720_60fps", "12866253-sd_640_360_30fps"),  # superficie del mar frente a la costa
    16430486: ("16430486-hd_1280_720_30fps", "16430486-sd_640_360_30fps", "violeta"),  # pareja de buceadores en el azul
    15810119: ("15810119-hd_1280_720_60fps", "15810119-sd_640_360_30fps"),  # buceadores sobre fondo mediterráneo
    16430488: ("16430488-hd_1280_720_30fps", "16430488-sd_640_360_30fps", "violeta"),  # buceadora con su instructor
    14285795: ("14285795-hd_1280_720_60fps", "14285795-sd_640_360_30fps"),  # descenso tranquilo en el azul
    27263871: ("12105583_1280_720_25fps", "12105579_640_360_25fps", "violeta"),        # Mar Rojo: buceador hacia un pecio
    13548155: ("13548155-hd_1280_720_60fps", "13548155-sd_640_360_30fps"),  # fondo de arrecife con buceadores
    18932577: ("18932577-hd_1280_720_60fps", "18932577-sd_640_360_30fps"),  # manta en Maldivas
    3990829: ("3990829-hd_1280_720_30fps", "3990829-sd_640_360_30fps"),     # buceadores de cerca
    13408629: ("13408629-hd_1280_720_25fps", "13408629-sd_640_360_25fps"),  # orilla a ras de agua
}


def PX(vid, size="hd"):
    """URL de un vídeo de Pexels en HD ("hd") o en versión ligera ("sd")."""
    f = PEXELS[vid][0 if size == "hd" else 1]
    return f"https://videos.pexels.com/video-files/{vid}/{f}.mp4"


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


def bg_video(vid, poster, first=False):
    """Vídeo de fondo. Aparece con un fundido cuando empieza a reproducirse
    (sin saltos desde una foto distinta). La foto (data-poster) solo se usa
    si el usuario tiene activado «reducir movimiento»."""
    pre = "metadata" if first else "none"
    tono = f" scene__bg--{PEXELS[vid][2]}" if len(PEXELS[vid]) > 2 else ""
    return (f'<video class="scene__bg scene__bg--video{tono}" muted loop playsinline preload="{pre}" '
            f'data-poster="{poster}" data-src="{PX(vid)}" data-src-sm="{PX(vid, "sd")}" '
            f'data-autoplay aria-hidden="true" tabindex="-1"></video>')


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

# ---------------------------------------------------------------- idiomas
# Cada página en español y su equivalente en inglés (mismo orden).
RUTAS = [
    ("/", "/en"),
    ("/realidad", "/en/reality"),
    ("/experiencias-de-realidad", "/en/experiences"),
    ("/primera-vez", "/en/first-dive"),
    ("/espana", "/en/tossa-de-mar"),
    ("/formaciones", "/en/diving-courses"),
    ("/egipto", "/en/red-sea"),
    ("/maldivas", "/en/maldives"),
    ("/sobre-nosotros", "/en/about-us"),
    ("/contacto", "/en/contact"),
    ("/aviso-legal", "/en/legal-notice"),
    ("/politica-de-privacidad", "/en/privacy-policy"),
    ("/politica-de-cookies", "/en/cookie-policy"),
    ("/condiciones-de-reserva", "/en/booking-conditions"),
]
ALT = {}
for _es, _en in RUTAS:
    ALT[_es] = _en
    ALT[_en] = _es


def lang_of(path):
    return "en" if path == "/en" or path.startswith("/en/") else "es"


def L(es_path, lang):
    """Ruta de una página en el idioma pedido."""
    return es_path if lang == "es" else ALT[es_path]


FLAG_ES = ('<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#c60b1e"/>'
           '<rect y="5" width="30" height="10" fill="#ffc400"/></svg>')
FLAG_EN = ('<svg viewBox="0 0 60 30" aria-hidden="true"><clipPath id="uk-c"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath>'
           '<path d="M0 0v30h60V0z" fill="#012169"/><path d="M0 0l60 30m0-30L0 30" stroke="#fff" stroke-width="6"/>'
           '<path d="M0 0l60 30m0-30L0 30" clip-path="url(#uk-c)" stroke="#C8102E" stroke-width="4"/>'
           '<path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#C8102E" stroke-width="6"/></svg>')

T = {
    "es": {
        "skip": "Saltar al contenido", "main": "Principal", "open": "Abrir menú",
        "reality": "Realidad", "exp": "Experiencias", "about": "Sobre nosotros", "contact": "Contacto",
        "home_aria": "ImmerseBeyond, ir al inicio", "book": "Reserva ya",
        "tagline": "Buceo, formación y viajes de buceo · Beyond the Surface",
        "ig_aria": "ImmerseBeyond en Instagram (abre en una pestaña nueva)",
        "mail_aria": "Escribir un correo a ImmerseBeyond",
        "legal": "Aviso legal", "privacy": "Política de privacidad", "cookies": "Política de cookies",
        "booking": "Condiciones de reserva", "home": "Inicio", "lang_label": "Idioma",
        "og_alt": "Logotipo de ImmerseBeyond sobre fondo azul océano", "locale": "es_ES",
    },
    "en": {
        "skip": "Skip to content", "main": "Main", "open": "Open menu",
        "reality": "Reality", "exp": "Experiences", "about": "About us", "contact": "Contact",
        "home_aria": "ImmerseBeyond, go to home page", "book": "Book now",
        "tagline": "Diving, training and dive trips · Beyond the Surface",
        "ig_aria": "ImmerseBeyond on Instagram (opens in a new tab)",
        "mail_aria": "Send an email to ImmerseBeyond",
        "legal": "Legal notice", "privacy": "Privacy policy", "cookies": "Cookie policy",
        "booking": "Booking conditions", "home": "Home", "lang_label": "Language",
        "og_alt": "ImmerseBeyond logo on an ocean-blue background", "locale": "en_GB",
    },
}

# ---------------------------------------------------------------- menú
EXPERIENCIAS = {
    "es": [
        ("/experiencias-de-realidad", "Todas las experiencias"),
        ("/primera-vez", "Bautizo de buceo"),
        ("/espana", "Salidas de buceo en Tossa de Mar"),
        ("/formaciones", "Cursos de buceo PADI"),
        ("/egipto", "Viaje de buceo al Mar Rojo"),
        ("/maldivas", "Maldivas en isla local"),
    ],
    "en": [
        ("/en/experiences", "All experiences"),
        ("/en/first-dive", "Try scuba diving"),
        ("/en/tossa-de-mar", "Diving trips in Tossa de Mar"),
        ("/en/diving-courses", "PADI diving courses"),
        ("/en/red-sea", "Red Sea dive trip"),
        ("/en/maldives", "Maldives local island"),
    ],
}


def lang_switch(path, lang):
    es_url = path if lang == "es" else ALT.get(path, "/")
    en_url = path if lang == "en" else ALT.get(path, "/en")
    cur_flag, cur_code = (FLAG_ES, "ES") if lang == "es" else (FLAG_EN, "EN")
    return f'''<div class="lang">
        <button class="lang__btn" type="button" aria-expanded="false" aria-controls="lang-list" aria-label="{T[lang]["lang_label"]}: {"Español" if lang == "es" else "English"}">{cur_flag}<span>{cur_code}</span>{CARET}</button>
        <ul class="lang__list" id="lang-list">
          <li><a href="{es_url}" hreflang="es" lang="es" data-lang="es"{' aria-current="true"' if lang == "es" else ""}>{FLAG_ES}<span>Español</span></a></li>
          <li><a href="{en_url}" hreflang="en" lang="en" data-lang="en"{' aria-current="true"' if lang == "en" else ""}>{FLAG_EN}<span>English</span></a></li>
        </ul>
      </div>'''


def header(path):
    lang = lang_of(path)
    t = T[lang]

    def cur(p):
        return ' aria-current="page"' if p == path else ""
    sub = "".join(f'<li><a href="{p}"{cur(p)}>{n}</a></li>' for p, n in EXPERIENCIAS[lang])
    return f'''<a class="skip" href="#contenido">{t["skip"]}</a>
<header class="header">
  <div class="header__bar">
    <nav class="nav" aria-label="{t["main"]}">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="{t["open"]}">{BURGER}</button>
      <ul class="nav__list" id="menu">
        <li><a class="nav__link" href="{L("/realidad", lang)}"{cur(L("/realidad", lang))}>{t["reality"]}</a></li>
        <li class="nav__item--sub">
          <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="submenu-exp">{t["exp"]} {CARET}</button>
          <ul class="nav__sub" id="submenu-exp">{sub}</ul>
        </li>
        <li><a class="nav__link" href="{L("/sobre-nosotros", lang)}"{cur(L("/sobre-nosotros", lang))}>{t["about"]}</a></li>
        <li><a class="nav__link" href="{L("/contacto", lang)}"{cur(L("/contacto", lang))}>{t["contact"]}</a></li>
      </ul>
    </nav>
    <a class="header__logo" href="{L("/", lang)}" aria-label="{t["home_aria"]}">
      <img src="/assets/img/logo-immersebeyond-blanco.png" alt="ImmerseBeyond" width="600" height="297">
    </a>
    <div class="header__cta">
      {lang_switch(path, lang)}
      <a class="btn btn--solid btn--sm" href="{L("/contacto", lang)}">{t["book"]}</a>
    </div>
  </div>
</header>'''


def depth_gauge(lang):
    """Medidor de profundidad: al bajar por la página «buceamos» de 0 a 30 m."""
    label = "Profundidad" if lang == "es" else "Depth"
    return (f'<div class="depth" aria-hidden="true"><span class="depth__label">{label}</span>'
            '<span class="depth__track"><span class="depth__mark"></span></span>'
            '<span class="depth__value">0 m</span></div>')


def whatsapp(lang):
    if not WHATSAPP:
        return ""
    txt = "Escríbenos por WhatsApp" if lang == "es" else "Message us on WhatsApp"
    return (f'<a class="wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="{txt}">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>'
            f'<span>{txt}</span></a>')


def footer(lang="es"):
    t = T[lang]
    exp = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in EXPERIENCIAS[lang][1:])
    return f'''<footer class="footer">
  <img class="footer__logo" src="/assets/img/logo-immersebeyond-blanco.png" alt="ImmerseBeyond" width="600" height="297" loading="lazy">
  <p>{t["tagline"]}</p>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <div class="footer__social">
    <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="{t["ig_aria"]}">{ICON_IG}</a>
    <a href="mailto:{EMAIL}" aria-label="{t["mail_aria"]}">{ICON_MAIL}</a>
  </div>
  <ul class="footer__nav" aria-label="{t["exp"]}">{exp}<li><a href="{L("/sobre-nosotros", lang)}">{t["about"]}</a></li><li><a href="{L("/contacto", lang)}">{t["contact"]}</a></li></ul>
  <p class="footer__legal">© 2026 ImmerseBeyond — Beyond the Surface ·
    <a href="{L("/aviso-legal", lang)}">{t["legal"]}</a> ·
    <a href="{L("/politica-de-privacidad", lang)}">{t["privacy"]}</a> ·
    <a href="{L("/politica-de-cookies", lang)}">{t["cookies"]}</a> ·
    <a href="{L("/condiciones-de-reserva", lang)}">{t["booking"]}</a></p>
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
    lang = lang_of(path)
    t = T[lang]
    canon = SITE + (path if path != "/" else "/")
    graph = [ORG]
    if path in ("/", "/en"):
        graph.append({"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": "ImmerseBeyond",
                      "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "/#organizacion"}})
    if crumbs:
        graph.append(breadcrumb([(L("/", lang), t["home"])] + crumbs))
    if extra_ld:
        graph.extend(extra_ld)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    alt_links = ""
    if path in ALT:
        es_p = path if lang == "es" else ALT[path]
        en_p = path if lang == "en" else ALT[path]
        alt_links = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_p}">\n'
                     f'<link rel="alternate" hreflang="en" href="{SITE}{en_p}">\n'
                     f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_p}">\n'
                     f'<meta property="og:locale:alternate" content="{T["en" if lang == "es" else "es"]["locale"]}">\n')
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
{alt_links}<meta name="theme-color" content="#0a1e2e">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/img/favicon-48.png">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/img/favicon-512.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:site_name" content="ImmerseBeyond">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t["og_alt"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMG}">
<meta name="twitter:image:alt" content="{t["og_alt"]}">
<link rel="preload" href="/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/fraunces-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://videos.pexels.com" crossorigin>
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
{footer(lang)}
{depth_gauge(lang)}
{whatsapp(lang)}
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
  {bg_video(13949303, MAR_CALMA, first=True)}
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

<section class="band band--trust" aria-label="Por qué bucear con ImmerseBeyond">
  <div class="wrap">
    <ul class="trust reveal">
      <li><strong>PADI Course Director</strong><span>El nivel más alto de instructor PADI</span></li>
      <li><strong>De bautizo a instructor</strong><span>Toda la formación en un mismo lugar</span></li>
      <li><strong>Tossa de Mar</strong><span>Salidas de mayo a septiembre</span></li>
      <li><strong>Mar Rojo y Maldivas</strong><span>Viajes de buceo en grupo</span></li>
    </ul>
  </div>
</section>

<section class="scene scene--tall">
  {bg_video(11466213, OLAS)}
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

<section class="band band--gift" aria-labelledby="regalo-titulo">
  <div class="wrap gift reveal">
    <div>
      <span class="kicker">Tarjeta regalo</span>
      <h2 id="regalo-titulo">Regala una inmersión</h2>
      <p class="lead">Un bautizo, una salida o un curso para alguien que quiere ver lo que hay bajo la superficie.</p>
    </div>
    <a class="btn btn--solid" href="/contacto">Pedir tarjeta regalo</a>
  </div>
</section>

<section class="scene scene--tall">
  {bg_video(14429580, BANCO_PECES)}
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
  {bg_video(12866253, OLAS, first=True)}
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
  {bg_video(16430486, ARRECIFE, first=True)}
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
  {bg_video(15810119, MAR_CALMA, first=True)}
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
  {bg_video(16430488, OLAS, first=True)}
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
  {bg_video(14285795, MAR_CALMA, first=True)}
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
  {bg_video(27263871, ARRECIFE, first=True)}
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
  {bg_video(13548155, OLAS)}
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
  {bg_video(18932577, PLAYA_MALDIVAS, first=True)}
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
  {bg_video(3990829, BANCO_PECES, first=True)}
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
        <video controls playsinline preload="none" poster="{Z('img_0687-ALp20NnaV2i0z7Ka.jpg', 1200)}" data-src="{PX(13548155)}" aria-label="Vídeo: inmersión a través de un arrecife de coral">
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
  {bg_video(14429580, BANCO_PECES)}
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
  {bg_video(13408629, OLAS, first=True)}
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


# ================================================================ ENGLISH VERSION
# Same structure as the Spanish pages, translated. Every page links to its
# Spanish twin through hreflang and the language selector.

home_en = f'''
<section class="scene scene--hero scene--light">
  {bg_video(13949303, MAR_CALMA, first=True)}
  <div class="scene__inner">
    <img class="hero-logo" src="/assets/img/logo-immersebeyond-blanco.png" alt="" width="600" height="297">
    <h1 class="hero-title">Scuba diving on the Costa Brava, diving courses and meaningful dive trips</h1>
    <p class="lead"><strong>Become part of it</strong></p>
    <div class="btn-row">
      <a class="btn btn--outline" href="/en/reality">Dive in</a>
      <a class="btn btn--solid" href="/en/contact">Book now</a>
    </div>
  </div>
  <span class="scroll-cue" aria-hidden="true"></span>
</section>

<section class="band band--trust" aria-label="Why dive with ImmerseBeyond">
  <div class="wrap">
    <ul class="trust reveal">
      <li><strong>PADI Course Director</strong><span>The highest PADI instructor rating</span></li>
      <li><strong>From first dive to instructor</strong><span>All your training in one place</span></li>
      <li><strong>Tossa de Mar</strong><span>Dive trips from May to September</span></li>
      <li><strong>Red Sea and Maldives</strong><span>Group dive trips</span></li>
    </ul>
  </div>
</section>

<section class="scene scene--tall">
  {bg_video(11466213, OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Beyond the surface...</h2>
    <p class="lead">A pioneering project that explores different ways of living to recover a sense of belonging to ourselves and to the world.</p>
    <a class="btn btn--outline" href="/en/about-us">Go deeper</a>
  </div>
</section>

<section class="band" aria-labelledby="exp-titulo">
  <div class="wrap">
    <div class="center reveal">
      <span class="kicker">Want to know more?</span>
      <h2 id="exp-titulo">Reality experiences</h2>
      <p class="lead">Diving courses, dive outings and trips where reality is lived hands-on.</p>
    </div>
    <div class="grid grid--2" style="margin-top:2.5rem">
      <a class="card card--link reveal" href="/en/first-dive">
        <img src="{Z('img_0688-A1azoWw7yesRO5jW.jpg', 900)}" alt="Diver descending along a line in blue water" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">No experience needed</span><h3>Try scuba diving</h3><p>Breathe, float, feel. Your first dive, in calm water with an instructor by your side.</p><span class="card__more">Discover</span></div>
      </a>
      <a class="card card--link reveal" href="/en/tossa-de-mar">
        <img src="{MAR_CALMA.replace('w=1920', 'w=900')}" alt="Calm sea off the coast" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">May – September</span><h3>Diving trips in Tossa de Mar</h3><p>Shore and boat dives on the Costa Brava.</p><span class="card__more">See trips</span></div>
      </a>
      <a class="card card--link reveal" href="/en/diving-courses">
        <img src="{FOTO['briefing_mapa'].replace('w=1200', 'w=900')}" alt="Instructor briefing students in front of a dive site map" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">From zero to pro</span><h3>PADI diving courses</h3><p>From your very first course to Divemaster and instructor, with a PADI Course Director.</p><span class="card__more">See courses</span></div>
      </a>
      <a class="card card--link reveal" href="/en/red-sea">
        <img src="{U('photo-1651871756929-09d7bde4e97d', 900)}" alt="Coral reef full of fish in the Red Sea" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Trips</span><h3>Red Sea and Maldives</h3><p>A liveaboard through the Southern Jewels and local-island life in the Maldives.</p><span class="card__more">See trips</span></div>
      </a>
    </div>
  </div>
</section>

<section class="scene scene--deep">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow">
    <div class="reveal">
      <h2>Mission</h2>
      <p class="lead"><strong>Our mission is to know ever more of the world we inhabit and our place in it.</strong></p>
      <p>We believe we only protect what we feel part of.</p>
      <p>We live in a time when we have more and more information. But information alone does not awaken the feeling of being part of ourselves and of the world we live in.</p>
      <p>That is why, at ImmerseBeyond, we set out to close that gap.</p>
      <p><strong>How do we do it?</strong><br>Through immersive experiences, in and out of the water, that help people discover more and more of the world we live in.</p>
    </div>
    <hr class="divider">
    <div class="reveal">
      <h2>Vision</h2>
      <p>Our vision is to make ImmerseBeyond a reference project in exploration, awareness and a sense of belonging to reality.</p>
      <p>We aim to build a community of people who don’t just travel or learn, but who experience, understand and inhabit life in a deeper, more responsible way.</p>
      <p>Because today there are many ways to “switch off” from everyday life, but fewer and fewer spaces that help us become part of the life we live and the world we inhabit.</p>
    </div>
  </div>
</section>

<section class="band band--gift" aria-labelledby="gift-title">
  <div class="wrap gift reveal">
    <div>
      <span class="kicker">Gift card</span>
      <h2 id="gift-title">Give the gift of a dive</h2>
      <p class="lead">A first dive, a dive trip or a course for someone who wants to see what lies beneath the surface.</p>
    </div>
    <a class="btn btn--solid" href="/en/contact">Ask for a gift card</a>
  </div>
</section>

<section class="scene scene--tall">
  {bg_video(14429580, BANCO_PECES)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Immerse yourself in reality...</h2>
    <p class="lead">We understand that there are as many realities as there are beings who inhabit them.</p>
    <p>That is why we invite you to immerse yourself in different realities, so you can learn to inhabit your own with more awareness, coherence and sense of belonging.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/en/experiences">See experiences</a><a class="btn btn--solid" href="/en/contact">Book now</a></div>
  </div>
</section>
'''
add("/en", "en/index.html", "Scuba diving Costa Brava & dive trips · ImmerseBeyond",
    "Diving courses, dive trips in Tossa de Mar (Costa Brava) and liveaboards in the Red Sea and Maldives, with a PADI instructor. Book your place.",
    home_en)

reality_en = f'''
<section class="scene scene--hero">
  {bg_video(12866253, OLAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">ImmerseBeyond</span>
    <h1>Reality</h1>
    <p class="lead">ImmerseBeyond works on the relationship between people and reality.</p>
    <p>We understand that there are as many realities as there are people who inhabit them.</p>
    <p>That is why we invite you to immerse yourself in different realities, so you can learn to inhabit your own with more awareness, coherence and sense of belonging.</p>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow center reveal">
    <h2>Reality experiences</h2>
    <p class="lead"><strong>The path of action</strong></p>
    <p>Diving, trips and courses where reality is lived.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/en/experiences">See experiences</a></div>
  </div>
  <div class="wrap" style="margin-top:3rem">
    <div class="grid grid--3">
      <div class="card reveal"><h3><a href="/en/first-dive">Try scuba diving</a></h3><p>Your first time underwater, no experience needed and with an instructor right next to you.</p></div>
      <div class="card reveal"><h3><a href="/en/tossa-de-mar">Dive trips in Tossa de Mar</a></h3><p>Shore and boat diving on the Costa Brava, from May to September.</p></div>
      <div class="card reveal"><h3><a href="/en/diving-courses">PADI courses</a></h3><p>Get started, improve your level or go pro, with online theory at your own pace.</p></div>
    </div>
  </div>
</section>
<section class="scene">
  {bg_img(BANCO_PECES)}
  <div class="scene__inner reveal"><h2>The dive starts here.</h2><a class="btn btn--solid" href="/en/contact">Book now</a></div>
</section>
'''
add("/en/reality", "en/reality.html", "Reality: diving to inhabit your life · ImmerseBeyond",
    "ImmerseBeyond works on the relationship between people and reality through diving, travel and training. Discover our reality experiences.",
    reality_en, crumbs=[("/en/reality", "Reality")])

exper_en = f'''
<section class="scene scene--hero">
  {bg_video(16430486, ARRECIFE, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Diving, nature and culture</span>
    <h1>Reality experiences</h1>
    <p class="lead">At <strong>ImmerseBeyond</strong> we don’t organise trips, we design <strong>contexts</strong>.</p>
    <p>We create reality experiences: mindful diving, nature and culture activities that leave a mark.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow center reveal">
    <p class="lead">Every adventure is more than visiting a place. It is a space to <strong>observe yourself</strong> and <strong>broaden your view</strong> of what it means to live connected to the planet.</p>
    <p>Our <strong>immersive transformation</strong> method turns every dive, every conversation and every encounter with nature into a chance to train calm, presence and a sense of belonging.</p>
  </div>
  <div class="wrap" style="margin-top:3rem">
    <h2 class="center reveal">The immersive transformation method</h2>
    <ol class="steps">
      <li class="reveal"><h3>Descent</h3><p>A change of context changes perception. Cultural, logistical, social and ecosystem distance raise new questions.</p></li>
      <li class="reveal"><h3>Diving</h3><p>Presence and belonging in and out of the water. Responsible diving, observing the marine environment and yourself within it, fewer artificial stimuli. But also connection with the group, the local culture and its daily life.</p></li>
      <li class="reveal"><h3>Ascent</h3><p>Integrating what you observed to come back with a broader, more coherent view.</p></li>
    </ol>
  </div>
</section>

<section class="band band--abismo" aria-labelledby="exp-lista">
  <div class="wrap">
    <h2 id="exp-lista" class="center reveal">Choose your experience</h2>
    <div class="grid grid--3" style="margin-top:2rem">
      <a class="card card--link reveal" href="/en/first-dive">
        <img src="{Z('img_0688-A1azoWw7yesRO5jW.jpg', 700)}" alt="Diver descending along a line into the blue" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Level 0 · The surface</span><h3>Try scuba diving</h3><p>For people who have never dived.</p><span class="card__more">View</span></div>
      </a>
      <a class="card card--link reveal" href="/en/tossa-de-mar">
        <img src="{MAR_CALMA.replace('w=1920', 'w=700')}" alt="Calm sea along the coast" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Spain</span><h3>Dive trips in Tossa de Mar</h3><p>Costa Brava, May to September.</p><span class="card__more">View</span></div>
      </a>
      <a class="card card--link reveal" href="/en/diving-courses">
        <img src="{FOTO['briefing_risas'].replace('w=1200', 'w=700')}" alt="Diving students with their instructor before getting in the water" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Spain</span><h3>Diving courses</h3><p>PADI courses from zero to pro.</p><span class="card__more">View</span></div>
      </a>
      <a class="card card--link reveal" href="/en/red-sea">
        <img src="{U('photo-1702381964715-dcb5667a92f1', 700)}" alt="Shark swimming in the open waters of the Red Sea" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Level 1 · The descent</span><h3>Red Sea, Egypt</h3><p>Liveaboard · 2027 (ask for dates).</p><span class="card__more">View</span></div>
      </a>
      <a class="card card--link reveal" href="/en/maldives">
        <img src="{PLAYA_MALDIVAS.replace('w=1920', 'w=700')}" alt="White sand beach and turquoise water in the Maldives" loading="lazy" decoding="async">
        <div class="card__body"><span class="card__tag">Level 2 · Depth</span><h3>Maldives, local island</h3><p>For divers and non-divers.</p><span class="card__more">View</span></div>
      </a>
      <div class="card reveal" style="display:flex;flex-direction:column;justify-content:center;text-align:center">
        <h3>More levels coming soon</h3><p>Have a destination in mind? Tell us.</p><a class="btn btn--outline btn--sm" href="/en/contact">Write to us</a>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow reveal">
    <h2 class="center">Levels of reality</h2>
    <p class="center">We group the experiences according to:</p>
    <div class="grid grid--3" style="margin-top:1.5rem">
      <div class="card"><h3>Degree of isolation</h3><p>Logistical transfers, hours of travel, number of flights.</p></div>
      <div class="card"><h3>Degree of infrastructure</h3><p>Access to basic services such as continuous electricity, mobile coverage / wifi, a nearby hospital, the need for advance planning...</p></div>
      <div class="card"><h3>Investment and commitment</h3><p>Average budget, minimum number of days, planning time.</p></div>
    </div>
  </div>
</section>
'''
add("/en/experiences", "en/experiences.html", "Diving experiences, courses and trips · ImmerseBeyond",
    "Dive trips in Spain, PADI courses and diving holidays around the world, designed as meaningful immersive experiences.",
    exper_en, crumbs=[("/en/experiences", "Reality experiences")])

faq_tossa_en = [
    ("When are the dive trips to Tossa de Mar?",
     "We run dive trips to Tossa de Mar from May to September. Ask us about dates, number of days and the dive plan."),
    ("Do you dive from the shore or from a boat?",
     "Both: there are shore dives and boat dives, depending on the dive plan for each trip."),
    ("What certification do I need?",
     "For the dive trips you need a diving certification and valid dive insurance. If you have never dived, start with a try dive or a beginner course."),
    ("How do I book?",
     "Write to us through the contact form or at info@immersebeyond.com and we will confirm availability by email."),
]
tossa_en = f'''
<section class="scene scene--hero">
  {bg_video(15810119, MAR_CALMA, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Tossa de Mar · Costa Brava</span>
    <h1>Diving trips in Tossa de Mar</h1>
    <p class="lead">Dive trips to Tossa de Mar from May to September. Shore dives and boat dives.</p>
    <ul class="facts"><li>May – September</li><li>Shore and boat</li><li>Tailor-made dive plan</li></ul>
    <div class="btn-row"><a class="btn btn--solid" href="/en/contact">Ask for info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Diving on the Costa Brava</h2>
    <p>The Costa Brava is where it all began: the ImmerseBeyond story starts at a dive centre on this coast. In Tossa de Mar we dive with a plan designed around each person’s level.</p>
    <p>Ask us about dates, number of days and the dive plan: we prepare every trip with you before we set off.</p>
    <h2>What a dive trip looks like</h2>
    <ol class="steps" style="margin-top:1rem">
      <li><h3>Plan</h3><p>We talk about your level and what you want to experience, and set the dates and number of dives.</p></li>
      <li><h3>Briefing</h3><p>Before every dive we go over the site, safety and what we are going to observe.</p></li>
      <li><h3>In the water</h3><p>We enter from the shore or from the boat and dive unhurried, fully present.</p></li>
    </ol>
    <h2>Frequently asked questions</h2>
    {faq_html(faq_tossa_en)}
  </div>
</section>
<section class="scene">
  {bg_img(FOTO['barco'], 'Diving instructor on board a dive boat')}
  <div class="scene__inner reveal"><h2>Shall we go down?</h2><p class="lead">Tell us which days suit you.</p><a class="btn btn--solid" href="/en/contact">Book now</a></div>
</section>
'''
add("/en/tossa-de-mar", "en/tossa-de-mar.html", "Diving in Tossa de Mar (Costa Brava) · ImmerseBeyond",
    "Shore and boat dives in Tossa de Mar from May to September, with a dive plan tailored to your level. Check dates and book.",
    tossa_en, crumbs=[("/en/experiences", "Experiences"), ("/en/tossa-de-mar", "Tossa de Mar")],
    extra_ld=[faq_ld(faq_tossa_en)])

courses_en = [
    ("Get started", "Start diving now: your first course to become a certified diver."),
    ("Improve your level", "Improve your level with any course or specialty."),
    ("Go pro", "Become a professional! Instructor and Divemaster courses."),
]
courses_en_html = f'''
<section class="scene scene--hero">
  {bg_video(16430488, OLAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">PADI courses</span>
    <h1>Diving courses</h1>
    <p class="lead">Dive training from <strong>zero</strong> to <strong>pro</strong>!</p>
    <p>We have a <strong>PADI Course Director</strong>, instructors and partner dive centres where we run our activities.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/en/contact">Book now!</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2 class="center reveal">Where are you starting from?</h2>
    <div class="grid grid--3" style="margin-top:2rem">
      {"".join(f'<div class="card reveal"><h3>{i+1}. {n}</h3><p>{d}</p></div>' for i, (n, d) in enumerate(courses_en))}
    </div>
    <p class="center reveal" style="margin-top:2rem">Any <strong>course</strong>, <strong>recreational</strong> or <strong>technical</strong>, just a <strong>click</strong> away!</p>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">Your course, step by step</h2>
    <ol class="steps" style="margin-top:2rem">
      <li class="reveal"><h3>Your course in one click</h3><p>Write to us and we’ll choose the right course for you together.</p></li>
      <li class="reveal"><h3>Online theory at your own pace</h3><p>Learn everything you need online, from home and at your own pace!</p></li>
      <li class="reveal"><h3>Into the water!</h3><p>Choose the ImmerseBeyond dive centre you prefer and... into the water!</p></li>
    </ol>
    <div class="gallery">
      <figure class="reveal"><img src="{FOTO['briefing_costa'].replace('w=1200', 'w=700')}" alt="Instructor and student checking diving equipment by the sea" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['briefing_grupo'].replace('w=1200', 'w=700')}" alt="Instructor explaining the dive to a group of students" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['fotosub'].replace('w=1200', 'w=700')}" alt="Diver with a camera photographing a coral reef" loading="lazy" decoding="async"></figure>
    </div>
    <div class="center"><a class="btn btn--solid" href="/en/contact">Into the water!</a></div>
  </div>
</section>
'''
add("/en/diving-courses", "en/diving-courses.html", "PADI diving courses on the Costa Brava · ImmerseBeyond",
    "Diving courses from beginner to professional: open water, specialties, Divemaster and instructor with a PADI Course Director. Online theory, sea training.",
    courses_en_html, crumbs=[("/en/experiences", "Experiences"), ("/en/diving-courses", "Diving courses")],
    extra_ld=[{"@type": "Course", "name": f"Diving course: {n}", "description": d, "inLanguage": "en",
               "provider": {"@id": SITE + "/#organizacion"}} for n, d in courses_en])

faq_first_en = [
    ("I’m a bit wary of the water.", "Perfect. We start where you can stand, at your own pace."),
    ("I’m not sure I’ll know how to breathe.", "You learn it on land. Two minutes and you’ve got it."),
    ("What if I feel overwhelmed?", "Signal, we stop, go up and come back when you want. No pressure."),
    ("Is it dangerous?", "It’s safe when it’s done properly. Here it’s done properly."),
    ("I’m not fit.", "You don’t need to be. It’s about control and calm, not strength."),
]
first_en = f'''
<section class="scene scene--hero">
  {bg_video(14285795, MAR_CALMA, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Try scuba diving · First time</span>
    <h1>Breathe, float, feel.</h1>
    <p class="lead"><strong>That’s diving.</strong></p>
    <p>It isn’t epic. It’s simple. You put on the gear, breathe normally and float effortlessly. You go down a few metres and the noise of the world switches off. That’s it.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/en/contact">I want to try!</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Why you’ll love it</h2>
    <ul>
      <li><strong>Little effort.</strong> The jacket holds you up. You move slowly.</li>
      <li><strong>Safe.</strong> Clear protocols, tested equipment and an instructor right next to you. No improvising.</li>
      <li><strong>Real mental calm.</strong> Silence, slow breathing and focus. The good kind of dopamine: presence, achievement, connection.</li>
      <li><strong>Connection with nature.</strong> Fish, corals and a blue that reminds you there is life beyond the one we know.</li>
      <li><strong>For normal people.</strong> You don’t need to be an athlete or “brave”. Just follow the instructions and want to try.</li>
    </ul>
    <h2>What you take home from a single dive</h2>
    <ul>
      <li>A clear head.</li>
      <li>The feeling of <em>“why didn’t I try this sooner?”</em></li>
      <li>A memory too big for your camera roll.</li>
      <li>An urge to go back down.</li>
    </ul>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">How does the first time work?</h2>
    <ol class="steps" style="margin-top:2rem">
      <li class="reveal"><h3>We explain</h3><p>The essentials: safety, signals...</p></li>
      <li class="reveal"><h3>Try it in calm water</h3><p>A pool or the edge of the sea, always accompanied.</p></li>
      <li class="reveal"><h3>Underwater stroll</h3><p>At shallow depth. You breathe, float and have fun.</p></li>
    </ol>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow reveal">
    <h2 class="center">Common doubts (and short answers)</h2>
    {faq_html([(f"“{q}”", a) for q, a in faq_first_en])}
  </div>
</section>
<section class="scene">
  {bg_img(FOTO['descenso'], 'Diver floating in the blue below the surface')}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>All you have to do</h2>
    <p class="lead">Breathe through your mouth and look around. We take care of the rest.</p>
    <p><strong>Diving isn’t for the few. It’s for whoever tries it.</strong></p>
    <a class="btn btn--solid" href="/en/contact">Dive safely</a>
  </div>
</section>
'''
add("/en/first-dive", "en/first-dive.html", "Try scuba diving: your first dive · ImmerseBeyond",
    "Try diving for the first time with an instructor, in calm water and with no previous experience. We explain everything step by step. Breathe, float, feel.",
    first_en, crumbs=[("/en/experiences", "Experiences"), ("/en/first-dive", "Try scuba diving")],
    extra_ld=[faq_ld(faq_first_en)])

species_en = [("Turtle", "Hawksbill, green..."), ("Dolphin", "Spinner dolphin"),
              ("Hammerhead shark", "Sphyrna lewini"), ("Oceanic whitetip shark", "Carcharhinus longimanus"),
              ("Dugong", "Dugong dugon"), ("Clownfish", "Amphiprion bicinctus"),
              ("Spotted eagle ray", "Aetobatus narinari"), ("Coral reefs", "Hard and soft coral")]
redsea_en = f'''
<section class="scene scene--hero">
  {bg_video(27263871, ARRECIFE, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Egypt · Red Sea</span>
    <h1>The Southern Jewels</h1>
    <p class="lead">A liveaboard dive trip through the southern Red Sea.</p>
    <ul class="facts"><li>8 days, 7 nights</li><li>12 – 19 September</li><li>2027 edition: ask for dates</li><li>Minimum level: Advanced (20 dives)</li></ul>
    <div class="btn-row"><a class="btn btn--solid" href="/en/contact">Ask for info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Description</h2>
    <p>From 12 to 19 September, join us for a week of diving in the <strong>Red Sea</strong> in <strong>Egypt</strong>!</p>
    <p>For 8 days and 7 nights the JP MARINE boat will be our home. A perfect chance to reconnect with nature and with yourself. Dive into the waters of the Red Sea on an expedition that visits some of its most iconic sites. Welcome to <strong>Red Sea — The Southern Jewels</strong>.</p>
    <h2>Dive sites</h2>
    <h3>Daedalus Reef</h3>
    <p>The iconic <strong>lighthouse</strong> in the middle of the sea. A reef that rises from 500 metres deep to the surface. Currents, big pelagics and encounters that remind you how small we are… and how alive the sea is.</p>
    <h3>Fury Shoals</h3>
    <p>A system of <strong>reefs</strong> full of contrast: coral gardens, light, calm and close-up biodiversity that invites you to observe without hurry.</p>
    <h3>Elphinstone Reef</h3>
    <p>An <strong>underwater cathedral</strong>. Vertical, imposing, deep. A site you don’t dive with technique alone: you dive it with presence.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1702381964715-dcb5667a92f1', 700)}" alt="Shark swimming in the Red Sea" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1633205719979-e47958ff6d93', 700)}" alt="Coral reef with a sea fan in the Red Sea" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1651247515420-2625b7724546', 700)}" alt="School of fish swimming by the reef" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap">
    <h2 class="center reveal">Marine life and possible sightings</h2>
    <ul class="species reveal" style="margin-top:2rem">{"".join(f"<li><strong>{a}</strong><em>{b}</em></li>" for a, b in species_en)}</ul>
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1533787896899-91b040188f57', 700)}" alt="Sea turtle swimming" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1651871979877-7afef92792c4', 700)}" alt="Two dolphins swimming underwater" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1706957776397-d5ba3576277a', 700)}" alt="Manta ray swimming in blue water" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="scene">
  {bg_video(13548155, OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Commitment to the places we visit</h2>
    <p>Throughout the trip we will highlight the importance of good practice both in and out of the water, offering another view of the ecosystem we visit and trying to understand local circumstances.</p>
    <p class="lead">For all the <strong>information, contact us</strong>. Let the dive begin!</p>
    <a class="btn btn--solid" href="/en/contact">Book here</a>
  </div>
</section>
'''
add("/en/red-sea", "en/red-sea.html", "Red Sea liveaboard dive trip · ImmerseBeyond",
    "8 days aboard through Daedalus, Elphinstone and Fury Shoals: hammerheads, oceanic whitetips and dugongs. Advanced level. Limited places, ask for dates.",
    redsea_en, crumbs=[("/en/experiences", "Experiences"), ("/en/red-sea", "Red Sea")],
    extra_ld=[dict(viaje_ld, name="Red Sea — The Southern Jewels (liveaboard)", inLanguage="en",
                   description="A week of liveaboard diving in the southern Red Sea: Daedalus Reef, Fury Shoals and Elphinstone Reef. Minimum level Advanced (20 dives).",
                   touristType="Advanced divers")])

maldives_en = f'''
<section class="scene scene--hero scene--light">
  {bg_video(18932577, PLAYA_MALDIVAS, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">Maldives · Omadhoo</span>
    <h1>Local island life</h1>
    <p class="lead">An experience for divers and non-divers.</p>
    <div class="btn-row"><a class="btn btn--solid" href="/en/contact">Ask for info</a></div>
  </div>
</section>
<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>Description</h2>
    <p>The Maldives is one of those places where the sea stops being scenery and becomes a system.</p>
    <p>The archipelago stretches across the Indian Ocean, forming thousands of coral islands surrounded by warm water and one of the richest marine biodiversities on the planet.</p>
    <p>But this experience isn’t just about diving or scenery.</p>
    <p>At ImmerseBeyond we travel to the Maldives to observe how our relationship with our surroundings changes when the ocean becomes the centre of everyday life.</p>
    <p>Here the pace is different. Distances are covered by boat. The tides set the day. Local life follows another logic. And the sea is present in everything.</p>
    <h2>Immerse yourself in the real Maldivian experience</h2>
    <p>You don’t need to be a diver to be part of the experience. You can live the Maldives in many ways: diving, snorkelling, exploring the island and observing local life...</p>
    <p>The aim isn’t to pile up activities. It’s to inhabit the place.</p>
    <h2>The ocean as a classroom</h2>
    <p>South Ari Atoll is one of the best-known places in the world to see large species. During the trip we will explore this ecosystem with respect and curiosity. We may encounter: whale sharks, oceanic mantas, coral reefs full of life, large schools of tropical fish...</p>
    <p>But beyond meeting these species, the aim is to learn to observe the ocean differently. To understand its balance. To grasp how a reef works. And to recognise the place we occupy within that system.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{U('photo-1607849989943-ce7e68a11ff0', 700)}" alt="White boat on turquoise water in the Maldives" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1666845992003-adaa79a59bf8', 700)}" alt="Sea turtle swimming in the Indian Ocean" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{U('photo-1637666931254-d5ca20143284', 700)}" alt="Sandy path between palm trees on a Maldivian local island" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>
<section class="band band--abismo">
  <div class="wrap wrap--narrow prose reveal">
    <h2>How the experience unfolds</h2>
    <p>The days are organised around the sea and island life.</p>
    <h3>In the morning</h3>
    <p>After breakfast, everyone chooses how to explore: diving (guided dives on some of the richest reefs in Ari Atoll), snorkelling (guided trips looking for mantas, turtles or whale sharks), or quiet exploring (beach, walks around the island, local life or water sports).</p>
    <h3>In the afternoon</h3>
    <p>Activities continue out of the water: a walk around the local island of Omadhoo, looking for dolphins at sunset, trips to sandbanks, local Maldivian food.</p>
    <p>Every moment is part of the experience.</p>
    <h2>The Maldives beyond paradise</h2>
    <p>The Maldives is usually associated with luxury and resorts. But there is another way to experience this archipelago. Closer. Simpler. More connected to local culture. On this trip we will live at the island’s real pace. Barefoot. With the sea always nearby.</p>
    <h2>An invitation to go deeper</h2>
    <p>The Maldives is part of <strong>Level 2 — Depth</strong> within our <a href="/en/experiences">Reality Experiences</a>. Here the trip already involves more distance from everyday surroundings. The context changes. Nature starts to take over. And the ocean becomes the thread running through the experience.</p>
    <p><strong>It’s not about going further. It’s about looking deeper.</strong></p>
  </div>
</section>
<section class="scene">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>Commitment to the places we visit</h2>
    <p>Throughout the trip we will highlight the importance of good practice both in and out of the water, offering another view of the ecosystem we visit and trying to understand local circumstances.</p>
    <p class="lead">For all the <strong>information, contact us</strong>. Let the dive begin!</p>
    <a class="btn btn--solid" href="/en/contact">Book here</a>
  </div>
</section>
'''
add("/en/maldives", "en/maldives.html", "Maldives local island: diving & snorkelling · ImmerseBeyond",
    "Live the Maldives on the local island of Omadhoo: diving and snorkelling in South Ari Atoll with whale sharks and mantas. For divers and non-divers.",
    maldives_en, crumbs=[("/en/experiences", "Experiences"), ("/en/maldives", "Maldives")],
    extra_ld=[{"@type": "TouristTrip", "name": "Maldives — Local island life (Omadhoo)",
               "description": "Diving, snorkelling and local life on the island of Omadhoo, South Ari Atoll.",
               "touristType": ["Divers", "Non-divers"], "inLanguage": "en",
               "provider": {"@id": SITE + "/#organizacion"}}])

about_en = f'''
<section class="scene scene--hero">
  {bg_video(3990829, BANCO_PECES, first=True)}
  <div class="scene__inner scene__inner--narrow">
    <span class="kicker">A journey into reality, yours</span>
    <h1>About us</h1>
    <p class="lead">ImmerseBeyond is a different way of looking at reality.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>What ImmerseBeyond is</h2>
    <p>ImmerseBeyond is a different way of looking at reality. A project that works on the relationship between people and the world they inhabit.</p>
    <p>We believe that many of today’s problems —personal, social and environmental— don’t come only from what we do, but from how we relate to reality: to ourselves, to others and to nature.</p>
    <p>When a person doesn’t feel part of the world, they don’t look after it. When they don’t feel part of their own life, they live it on autopilot.</p>
    <p>At ImmerseBeyond we use real experiences —especially diving and contact with nature— as tools to feel belonging, presence and responsibility again.</p>
    <p>Not from empty theory. From lived experience. We don’t promise to change your life. We invite you to inhabit it differently.</p>

    <h2>Why ImmerseBeyond exists</h2>
    <p>We live in a time of digital hyperconnection and real disconnection. More information than ever, but less presence. More stimuli than ever, but less meaning.</p>
    <p>ImmerseBeyond was born from a simple question:</p>
    <p class="lead"><strong>What if, instead of separating ourselves from reality, we learned to relate to it better?</strong></p>
    <p>Our work rests on three pillars:</p>
  </div>
  <div class="wrap">
    <ol class="steps" style="margin-top:1.5rem">
      <li class="reveal"><h3>Reality</h3><p>We don’t talk about abstract ideas, but about everyday life: how we think, how we react, how we relate and how we make decisions.</p></li>
      <li class="reveal"><h3>Experience</h3><p>We believe awareness isn’t learned just by reading. It is trained by living: breathing differently, slowing down, leaving the noise behind and connecting with real environments.</p></li>
      <li class="reveal"><h3>Integration</h3><p>We don’t seek escape or escapism. Everything you live at ImmerseBeyond is designed so you return to your life with more clarity, coherence and responsibility.</p></li>
    </ol>
  </div>
</section>

<section class="band band--abismo" aria-labelledby="quien">
  <div class="wrap">
    <div class="media">
      <div class="media__video reveal">
        <video controls playsinline preload="none" poster="{Z('img_0687-ALp20NnaV2i0z7Ka.jpg', 1200)}" data-src="{PX(13548155)}" aria-label="Video: a dive through a coral reef">
          <track kind="captions" srclang="en" label="No dialogue" src="/assets/video/no-dialogue.vtt" default>
        </video>
      </div>
      <div class="media__text reveal">
        <span class="kicker">Who’s behind it</span>
        <h2 id="quien">Román García Zamora</h2>
        <p><strong>Founder of ImmerseBeyond · Diving instructor</strong></p>
        <p>My name is Román and I’m a diving instructor and the creator of ImmerseBeyond. I have spent much of my life at sea. First as a diver, then as an instructor, travelling through different countries and getting to know very different realities.</p>
        <p>Over time I realised something that changed the way I see the world: diving didn’t just transform people technically, it also transformed them as human beings.</p>
        <div class="links">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}<span><strong>Follow me on Instagram</strong><small>@immersebeyond · dives, trips and training</small></span></a>
          <a href="{REEL}" target="_blank" rel="noopener">{ICON_PLAY}<span><strong>Watch the video on Instagram</strong><small>ImmerseBeyond reel</small></span></a>
        </div>
      </div>
    </div>
  </div>
  <div class="wrap wrap--narrow prose reveal" style="margin-top:3.5rem">
    <p>I saw them become more present, more humble, more connected to nature, more aware of their place in the world. And I understood that what happened underwater had a lot to do with what we lack above it.</p>
    <p>That is where ImmerseBeyond comes from: from joining my experience at sea with a deeper personal search about awareness, responsibility and the way we inhabit our lives.</p>
    <p>I don’t speak from a pedestal. I speak from the road travelled, from my own crises, questions and lessons. I’m not interested in creating followers. I’m interested in helping people become more present, freer and more responsible.</p>
  </div>
  <div class="wrap">
    <div class="gallery">
      <figure class="reveal"><img src="{FOTO['equipo'].replace('w=1200', 'w=700')}" alt="ImmerseBeyond instructor getting his diving equipment ready" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['selfie'].replace('w=1200', 'w=700')}" alt="Diver underwater with mask and regulator" loading="lazy" decoding="async"></figure>
      <figure class="reveal"><img src="{FOTO['barco'].replace('w=1200', 'w=700')}" alt="Diving instructor on board a boat" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>

<section class="scene scene--deep">
  {bg_img(OLAS)}
  <div class="scene__inner scene__inner--narrow reveal">
    <span class="kicker">Where it all began...</span>
    <h2>Everyone has a place that is their refuge...</h2>
    <div class="quote">
      <p>Mine, since I was little, has been the <strong>sea</strong>.</p>
      <p>My parents ran a <strong>dive centre</strong> on the Costa Brava, and I practically learned to breathe underwater before I learned to tie my shoelaces.</p>
      <p>My father told me about <strong>faraway seas</strong> full of life. My mother taught me to <strong>care</strong>, <strong>conserve</strong> and dream of leaving a <strong>better world</strong>.</p>
      <p>With them I understood that the sea isn’t only <strong>adventure</strong>; it is also <strong>respect</strong>, <strong>responsibility</strong> and <strong>belonging</strong> to something <strong>bigger</strong>.</p>
      <p>But as I grew up I swapped the <strong>blue for the routine of the city.</strong> Little by little I <strong>drifted away</strong> from that <strong>connection</strong> with nature, with reality. I finished my studies without really knowing <strong>who I was</strong>, <strong>what I truly wanted</strong> from life or what to do with it.</p>
      <p>Until I <strong>dived into my own mind</strong> and found myself. I reconnected with a very deep part of me: diving. That safe place from my childhood gave me <strong>peace</strong> again. A perfect tool to step out of the noise and stress of a way of living that didn’t fulfil me...</p>
      <p>At that moment it became clear. I became an <strong>instructor</strong> and started thinking about how I could show the world what it feels like to be connected to <strong>who you are and what you do</strong>...</p>
      <p>And that is how this project was born. ImmerseBeyond isn’t just my story; it’s an invitation for everyone to find their own way of inhabiting the world. Reality. <strong>Mine</strong>, and <strong>yours</strong> too.</p>
    </div>
    <p class="signature">Welcome.<br>Román.</p>
  </div>
</section>

<section class="band">
  <div class="wrap wrap--narrow prose reveal">
    <h2>What ImmerseBeyond is not</h2>
    <p>To be clear from the start:</p>
    <ul><li>We are not fast-consumption tourism.</li><li>We don’t sell magic formulas.</li><li>We are not a spiritual project.</li></ul>
    <p>We are a realistic project for real people who want to live with more awareness while keeping their feet on the ground.</p>
    <h2>Our vision</h2>
    <p>We believe real change doesn’t start by saving the world, but by feeling part of it again.</p>
    <p>When a person feels part of it: they care more, listen more, consume less out of inertia, live with more coherence.</p>
    <p>That is what ImmerseBeyond exists for: to help people immerse themselves in reality and inhabit their lives again with more awareness, belonging and responsibility.</p>
  </div>
</section>

<section class="scene">
  {bg_video(14429580, BANCO_PECES)}
  <div class="scene__inner scene__inner--narrow reveal">
    <h2>The immersive transformation method</h2>
    <p class="lead">Immersion · Connection · Transformation</p>
    <p>Connecting with yourself through nature means using the natural environment as a mirror. When you immerse yourself in nature, you step away from the daily noise and can hear yourself more clearly.</p>
    <p>Conversely, when you are fully present, you feel part of something bigger. Nature helps you know yourself. And when that happens... you recognise your connection with nature.</p>
    <div class="btn-row"><a class="btn btn--outline" href="/en/experiences">See experiences</a><a class="btn btn--solid" href="/en/contact">Book now</a></div>
  </div>
</section>
'''
add("/en/about-us", "en/about-us.html", "About us · ImmerseBeyond, diving with meaning",
    "Román García Zamora, a diving instructor who grew up in a dive centre on the Costa Brava, created ImmerseBeyond to reconnect people with the sea.",
    about_en, crumbs=[("/en/about-us", "About us")],
    extra_ld=[{"@type": "AboutPage", "url": SITE + "/en/about-us", "name": "About ImmerseBeyond", "inLanguage": "en",
               "about": {"@id": SITE + "/#organizacion"},
               "mainEntity": {"@type": "Person", "name": "Román García Zamora", "jobTitle": "Diving instructor",
                              "worksFor": {"@id": SITE + "/#organizacion"}, "sameAs": [INSTAGRAM]}}])

contact_en = f'''
<section class="scene scene--hero">
  {bg_video(13408629, OLAS, first=True)}
  <div class="scene__inner">
    <span class="kicker">Book or ask us a question now</span>
    <h1>Contact and bookings</h1>
    <p class="lead">Tell us what you’d like to experience and we’ll reply by email with dates and availability.</p>
    <form class="form reveal" id="form-reserva" method="post" name="reserva-en" data-netlify="true" netlify-honeypot="empresa" data-lang="en">
      <input type="hidden" name="form-name" value="reserva-en">
      <p class="sr-only"><label>Do not fill in: <input name="empresa" tabindex="-1" autocomplete="off"></label></p>
      <div><label for="f-nombre">Full name *</label><input id="f-nombre" name="nombre" autocomplete="name" required></div>
      <div class="grid grid--2" style="gap:1.1rem">
        <div><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div><label for="f-tel">Phone (optional)</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel"></div>
      </div>
      <div><label for="f-tipo">Type of booking / enquiry *</label>
        <select id="f-tipo" name="tipo" required>
          <option value="">Choose an option</option>
          <option>Try scuba diving (first time)</option>
          <option>Diving course</option>
          <option>Dive trips in Spain (Tossa de Mar)</option>
          <option>Trip: Red Sea, Egypt</option>
          <option>Trip: Maldives</option>
          <option>Other enquiry</option>
        </select></div>
      <div><label for="f-msg">Booking / enquiry *</label><textarea id="f-msg" name="mensaje" required placeholder="Dates, number of people, diving level..."></textarea></div>
      <label class="form__check"><input type="checkbox" name="privacidad" required> <span>I have read and accept the <a href="/en/privacy-policy">privacy policy</a> *</span></label>
      <p class="form__note">Data controller: Román García Zamora (ImmerseBeyond). Purpose: to answer your request. You can exercise your rights at {EMAIL}.</p>
      <button class="btn btn--solid" type="submit">Send</button>
      <p class="form__status" role="status" aria-live="polite"></p>
    </form>
    <p style="margin-top:1.5rem">Prefer email? Write to us at <a href="mailto:{EMAIL}">{EMAIL}</a> or on <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>. We reply in Spanish and English.</p>
  </div>
</section>
'''
add("/en/contact", "en/contact.html", "Contact and bookings · ImmerseBeyond",
    "Book a try dive, a diving course, a dive trip in Tossa de Mar or a trip to the Red Sea or the Maldives. Write to us and we’ll reply with dates.",
    contact_en, crumbs=[("/en/contact", "Contact")],
    extra_ld=[{"@type": "ContactPage", "url": SITE + "/en/contact", "inLanguage": "en", "about": {"@id": SITE + "/#organizacion"}}])

NOTA_EN = ('<p class="form__note" style="margin-bottom:2rem">This is an English translation provided for convenience. '
           'In the event of any discrepancy, the <a href="{es}">Spanish version</a> shall prevail.</p>')


def legal_en(path, fname, h1, title, desc, html):
    body = f'''<section class="legal"><div class="prose"><h1>{h1}</h1>{NOTA_EN.format(es=ALT[path])}{html}</div></section>'''
    add(path, fname, title, desc, body, crumbs=[(path, h1)])


legal_en("/en/legal-notice", "en/legal-notice.html", "Legal notice", "Legal notice · ImmerseBeyond",
         "Legal notice for the ImmerseBeyond website: owner, terms of use, intellectual property and liability.", f'''
<h2>Owner: Román García Zamora (ImmerseBeyond)</h2>
<p>Address: Calle Felipe Coscolla Nº 1, 3ºC, Huesca (Spain).</p>
<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Website: <a href="{SITE}">www.immersebeyond.com</a></p>
<h2>Purpose</h2>
<p>This legal notice governs the use of the website <a href="{SITE}">www.immersebeyond.com</a>, owned by Román García Zamora (hereinafter, “ImmerseBeyond”).</p>
<h2>Terms of use</h2>
<p>Accessing and using this website makes you a user and implies acceptance of these terms of use. Users undertake to make appropriate use of the content and not to use it for unlawful activities or activities contrary to good faith.</p>
<h2>Intellectual and industrial property</h2>
<p>All content on the website, including texts, images, logos and designs, is the property of ImmerseBeyond or of third parties who have authorised its use. Reproduction without express consent is prohibited.</p>
<h2>Liability</h2>
<p>ImmerseBeyond is not responsible for any misuse users make of the published content, nor for third-party information linked from this website.</p>''')

legal_en("/en/privacy-policy", "en/privacy-policy.html", "Privacy policy", "Privacy policy · ImmerseBeyond",
         "How ImmerseBeyond handles your personal data: data controller, purpose, retention, legal basis and your rights.", f'''
<p class="lead">At ImmerseBeyond we take the protection of your personal data very seriously.</p>
<p>Data controller: Román García Zamora (ImmerseBeyond)</p>
<p>Contact email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Purpose</h2>
<p>The data we collect through forms or emails is used only to:</p>
<ul><li>Answer requests for information about our courses and trips.</li><li>Send communications related to ImmerseBeyond if the user expressly authorises it.</li></ul>
<h2>Retention</h2>
<p>Data will be kept for as long as there is a commercial relationship or until the user requests its deletion.</p>
<h2>Legal basis</h2>
<p>Your data is processed on the basis of the consent you give when filling in a form or sending us an email.</p>
<h2>Recipients</h2>
<p>Data will not be shared with third parties except where required by law.</p>
<h2>Rights</h2>
<p>You can exercise your rights of access, rectification, erasure, restriction and objection by sending an email to <a href="mailto:{EMAIL}">{EMAIL}</a> with the subject “Data protection”.</p>''')

legal_en("/en/cookie-policy", "en/cookie-policy.html", "Cookie policy", "Cookie policy · ImmerseBeyond",
         "Which cookies the ImmerseBeyond website uses and how you can configure or disable them.", f'''
<h2>What are cookies?</h2>
<p>They are small files installed in your browser when you visit our website, which allow your preferences to be recognised.</p>
<h2>Which cookies do we use?</h2>
<ul><li>Technical cookies: necessary for the basic operation of the website.</li>
<li>Analytics cookies: such as Google Analytics, which help us understand how the website is used and improve the user experience.</li>
<li>Third-party cookies: may be installed by external services such as YouTube videos or social media buttons.</li></ul>
<h2>How can you disable them?</h2>
<p>You can configure or reject cookies in your browser settings. Please note that disabling them may affect how the website works.</p>
<p>By browsing <a href="{SITE}">www.immersebeyond.com</a> you accept the use of cookies under the conditions described in this policy.</p>''')

legal_en("/en/booking-conditions", "en/booking-conditions.html", "Booking conditions", "Booking conditions · ImmerseBeyond",
         "ImmerseBeyond booking conditions: booking process, diving activities, liability, cancellations and insurance.", '''
<h2>1. Booking process</h2>
<ul><li>Booking requests are made through the website form or by direct contact.</li>
<li>Once received, the place will be <strong>subject to availability and confirmation with the partner resort or centre</strong>.</li>
<li>Each resort may set its own booking and cancellation conditions, which the customer must accept when making payment.</li>
<li>ImmerseBeyond will confirm acceptance of the booking by email.</li></ul>
<h2>2. Diving activities</h2>
<ul><li>All diving activities included in a trip are carried out under the <strong>direct responsibility and logistics of the partner resort or dive centre</strong>.</li>
<li>ImmerseBeyond accompanies and guides the experience as a facilitator, but the safety and technical execution of the dives are the responsibility of the resort or centre.</li>
<li>Every participant must hold a valid diving certification and dive insurance.</li></ul>
<h2>3. ImmerseBeyond’s liability</h2>
<ul><li>ImmerseBeyond organises and accompanies the experience in its educational, introspective and personal-connection dimension.</li>
<li>We are not responsible for incidents related to flights, external accommodation, local transport or diving operations managed by third parties.</li>
<li>Our liability is limited to the services expressly contracted with ImmerseBeyond.</li></ul>
<h2>4. Cancellations and refunds</h2>
<ul><li>Cancellation and refund conditions are subject to the <strong>specific policies of each partner resort or centre</strong>.</li>
<li>ImmerseBeyond will inform you of these conditions before confirming the booking.</li></ul>
<h2>5. Insurance</h2>
<ul><li>Every participant must have:
  <ul><li>Valid <strong>dive insurance</strong>.</li><li><strong>Travel insurance</strong> (recommended) covering cancellations, medical emergencies and repatriation.</li></ul></li>
<li>ImmerseBeyond will not cover costs arising from a lack of insurance.</li></ul>''')


# ================================================================ 404
add("/404", "404.html", "Página no encontrada · ImmerseBeyond",
    "La página que buscas no existe o se ha movido.", f'''
<section class="scene scene--hero">
  {bg_video(11466213, OLAS, first=True)}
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
        out = ROOT / fname
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        if not noindex:
            urls.append(path)
    prio = {"/": "1.0", "/primera-vez": "0.9", "/espana": "0.9", "/formaciones": "0.9", "/egipto": "0.8",
            "/maldivas": "0.8", "/experiencias-de-realidad": "0.8", "/sobre-nosotros": "0.7", "/contacto": "0.7",
            "/realidad": "0.6"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        es_p = u if lang_of(u) == "es" else ALT[u]
        pr = prio.get(es_p, "0.3")
        if lang_of(u) == "en":
            pr = f"{max(float(pr) - 0.2, 0.1):.1f}"
        alts = ""
        if u in ALT:
            en_p = ALT[es_p]
            alts = (f'<xhtml:link rel="alternate" hreflang="es" href="{SITE}{es_p}"/>'
                    f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{en_p}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{es_p}"/>')
        sm.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{FECHA}</lastmod><priority>{pr}</priority>{alts}</url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    print(f"{len(PAGES)} páginas generadas, {len(urls)} en el sitemap")


if __name__ == "__main__":
    main()
