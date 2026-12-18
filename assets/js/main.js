/* ImmerseBeyond — interacción básica (sin dependencias) */
(function () {
  "use strict";
  var header = document.querySelector(".header");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Cabecera: transparente sobre el vídeo, turquesa al hacer scroll */
  function onScroll() {
    if (header) header.classList.toggle("is-solid", window.scrollY > 40);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* Menú móvil */
  var menuBtn = document.querySelector(".menu-btn");
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = header.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
    });
  }

  /* Submenú "Experiencias" */
  document.querySelectorAll(".nav__toggle").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".nav__item--sub");
      var open = item.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    document.querySelectorAll(".nav__item--sub.is-open").forEach(function (i) {
      i.classList.remove("is-open");
      var b = i.querySelector(".nav__toggle");
      if (b) { b.setAttribute("aria-expanded", "false"); b.focus(); }
    });
    if (header && header.classList.contains("is-open")) menuBtn.click();
  });
  document.addEventListener("click", function (e) {
    document.querySelectorAll(".nav__item--sub.is-open").forEach(function (i) {
      if (!i.contains(e.target)) {
        i.classList.remove("is-open");
        var b = i.querySelector(".nav__toggle");
        if (b) b.setAttribute("aria-expanded", "false");
      }
    });
  });

  /* Selector de idioma */
  var lang = document.querySelector(".lang");
  if (lang) {
    var lb = lang.querySelector(".lang__btn");
    lb.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = lang.classList.toggle("is-open");
      lb.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("click", function (e) {
      if (!lang.contains(e.target)) { lang.classList.remove("is-open"); lb.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && lang.classList.contains("is-open")) { lang.classList.remove("is-open"); lb.setAttribute("aria-expanded", "false"); lb.focus(); }
    });
    lang.querySelectorAll("a[data-lang]").forEach(function (a) {
      a.addEventListener("click", function () { try { localStorage.setItem("ib-lang", a.dataset.lang); } catch (err) {} });
    });
  }

  /* Vídeos de fondo: se cargan al acercarse a la pantalla.
     Con "reducir movimiento" activado se queda la imagen fija (poster). */
  var bgVideos = document.querySelectorAll("video[data-src]");
  function loadVideo(v) {
    if (v.dataset.loaded) return;
    v.dataset.loaded = "1";
    var s = document.createElement("source");
    s.src = v.dataset.src;
    s.type = "video/mp4";
    v.appendChild(s);
    v.load();
    if (v.autoplay || v.hasAttribute("data-autoplay")) {
      var p = v.play();
      if (p && p.catch) p.catch(function () {});
    }
  }
  if (!reduce && "IntersectionObserver" in window) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) {
          loadVideo(v);
          if (v.hasAttribute("data-autoplay")) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        } else if (v.dataset.loaded && v.hasAttribute("data-autoplay")) {
          v.pause();
        }
      });
    }, { rootMargin: "200px 0px" });
    bgVideos.forEach(function (v) { vio.observe(v); });
  } else if (!reduce) {
    bgVideos.forEach(loadVideo);
  }
  /* El vídeo con controles (no de fondo) se carga siempre, sin autoplay */
  document.querySelectorAll("video[data-src][controls]").forEach(function (v) {
    if (reduce) loadVideo(v);
  });

  /* Aparición suave del contenido */
  var reveals = document.querySelectorAll(".reveal");
  if (!reduce && "IntersectionObserver" in window) {
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); rio.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (r) { rio.observe(r); });
  } else {
    reveals.forEach(function (r) { r.classList.add("is-visible"); });
  }

  /* Formulario de contacto.
     Si el formulario tiene un "action" (Formspree, Netlify Forms, PHP…)
     se envía de forma normal. Si no, se abre el correo con los datos. */
  var form = document.querySelector("#form-reserva");
  if (form) {
    form.addEventListener("submit", function (e) {
      if (form.getAttribute("action")) return;
      e.preventDefault();
      if (!form.reportValidity()) return;
      var d = new FormData(form);
      var en = form.dataset.lang === "en";
      var body = (en ? "Name: " : "Nombre: ") + d.get("nombre") + "\n" +
        "Email: " + d.get("email") + "\n" +
        (en ? "Phone: " : "Teléfono: ") + (d.get("telefono") || "-") + "\n" +
        (en ? "Type of booking/enquiry: " : "Tipo de reserva/consulta: ") + d.get("tipo") + "\n\n" + d.get("mensaje");
      window.location.href = "mailto:info@immersebeyond.com?subject=" +
        encodeURIComponent((en ? "Website booking/enquiry: " : "Reserva/consulta web: ") + d.get("tipo")) +
        "&body=" + encodeURIComponent(body);
      var st = form.querySelector(".form__status");
      if (st) st.textContent = en
        ? "Your email app has opened with the enquiry ready. If it didn’t, write to info@immersebeyond.com."
        : "Se ha abierto tu programa de correo con la consulta preparada. Si no se abre, escríbenos a info@immersebeyond.com.";
    });
  }
})();
