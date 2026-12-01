// Portfólio v3: motion progressivo. Sem JS, o site funciona e mostra tudo.
(function () {
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  // ---------- relógio de São Paulo e ano ----------
  var clocks = document.querySelectorAll("[data-clock]");
  function tick() {
    var t = new Intl.DateTimeFormat("pt-BR", { hour: "2-digit", minute: "2-digit", timeZone: "America/Sao_Paulo" }).format(new Date());
    clocks.forEach(function (el) { el.textContent = t; });
  }
  if (clocks.length) { tick(); setInterval(tick, 15000); }
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // ---------- rolagem suave (só mouse/trackpad, sem redução de movimento) ----------
  var lenis = null;
  if (!calm && fine && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, smoothWheel: true });
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(0);
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        var id = a.getAttribute("href");
        var target = id.length > 1 && document.querySelector(id);
        if (!target) return;
        e.preventDefault();
        lenis.scrollTo(target, { offset: -64 });
        history.replaceState(null, "", id);
      });
    });
  }

  // ---------- texto que vai de cinza para preto conforme a rolagem ----------
  var scrubbers = [];
  if (!calm) {
    document.querySelectorAll("[data-scrub]").forEach(function (el) {
      var words = [];
      (function walk(node) {
        Array.prototype.slice.call(node.childNodes).forEach(function (n) {
          if (n.nodeType === 3) {
            var frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach(function (part) {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
              var s = document.createElement("span");
              s.className = "w"; s.textContent = part;
              frag.appendChild(s); words.push(s);
            });
            n.parentNode.replaceChild(frag, n);
          } else if (n.nodeType === 1) { walk(n); }
        });
      })(el);
      scrubbers.push({ el: el, words: words });
    });
  }
  function scrub() {
    var vh = window.innerHeight;
    scrubbers.forEach(function (s) {
      var r = s.el.getBoundingClientRect();
      var start = vh * 0.9, end = vh * 0.4;
      var p = (start - r.top) / (start - end + r.height * 0.5);
      p = Math.max(0, Math.min(1, p));
      var n = Math.round(p * s.words.length);
      for (var i = 0; i < s.words.length; i++) s.words[i].classList.toggle("on", i < n);
    });
  }

  // ---------- cabeçalho: borda ao rolar, some ao descer, volta ao subir ----------
  var header = document.querySelector("[data-header]");
  var lastY = window.scrollY;
  function onScroll() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("is-scrolled", y > 8);
      var down = y > lastY + 2 && y > 500;
      var up = y < lastY - 2;
      if (down && !header.contains(document.activeElement)) header.classList.add("is-hidden");
      else if (up || y < 500) header.classList.remove("is-hidden");
    }
    lastY = y;
    scrub();
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", scrub, { passive: true });
  onScroll();

  // ---------- títulos: letras subindo ----------
  function playTitles() {
    document.querySelectorAll("[data-split]").forEach(function (el) {
      el.querySelectorAll(".char").forEach(function (c, i) { c.style.transitionDelay = (i * 0.035) + "s"; });
      requestAnimationFrame(function () { el.classList.add("go"); });
    });
  }

  // ---------- números das métricas que rolam até o valor ----------
  function countUp(el) {
    var txt = el.textContent;
    var m = txt.match(/\d+(?:[.,]\d+)?/);
    if (!m) return;
    var raw = m[0], dec = raw.indexOf(",") > -1 ? raw.split(",")[1].length : 0;
    var target = parseFloat(raw.replace(".", "").replace(",", "."));
    var before = txt.slice(0, m.index), after = txt.slice(m.index + raw.length);
    el.setAttribute("aria-label", txt);
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
      el.textContent = before + (target * e).toFixed(dec).replace(".", ",") + after;
      if (k < 1) requestAnimationFrame(step); else el.textContent = txt;
    }
    requestAnimationFrame(step);
  }

  // ---------- imagens que se revelam ao entrar na tela ----------
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        if (e.target.hasAttribute("data-count")) { if (!calm) countUp(e.target); }
        else e.target.classList.add("in");
        io.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    document.querySelectorAll("[data-reveal], [data-count]").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll("[data-reveal]").forEach(function (el) { el.classList.add("in"); });
  }

  // ---------- entrada curta na home, uma vez por visita ----------
  var seen = false;
  try { seen = sessionStorage.getItem("rs-intro") === "1"; } catch (e) {}
  if (!calm && document.querySelector(".hero") && !seen) {
    try { sessionStorage.setItem("rs-intro", "1"); } catch (e) {}
    var curtain = document.createElement("div");
    curtain.className = "intro-curtain";
    curtain.setAttribute("aria-hidden", "true");
    curtain.innerHTML = "<ol>" + "RODOLFO".split("").map(function (l) { return "<li>" + l + "</li>"; }).join("") + "</ol>";
    document.body.appendChild(curtain);
    var lis = curtain.querySelectorAll("li");
    lis.forEach(function (li, i) { setTimeout(function () { li.classList.add("on"); }, 60 + i * 70); });
    setTimeout(function () { lis[0].classList.add("hit"); }, 650);
    setTimeout(function () {
      curtain.classList.add("done");
      setTimeout(playTitles, 250);
      setTimeout(function () { curtain.remove(); }, 1000);
    }, 950);
  } else {
    playTitles();
  }

  // ---------- pílula "Ver case" que segue o mouse ----------
  var targets = document.querySelectorAll("[data-cursor]");
  if (fine && !calm && targets.length) {
    var pill = document.createElement("div");
    pill.className = "cursor-pill";
    pill.setAttribute("aria-hidden", "true");
    pill.textContent = "Ver case";
    document.body.appendChild(pill);
    window.addEventListener("pointermove", function (e) {
      pill.style.setProperty("--x", e.clientX + "px");
      pill.style.setProperty("--y", e.clientY + "px");
    }, { passive: true });
    targets.forEach(function (t) {
      t.addEventListener("pointerenter", function () { pill.classList.add("is-on"); });
      t.addEventListener("pointerleave", function () { pill.classList.remove("is-on"); });
    });
  }
})();
