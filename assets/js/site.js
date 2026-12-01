// Comportamentos pequenos e progressivos: o site funciona sem JS.
(function () {
  // borda no cabeçalho depois de rolar
  var header = document.querySelector("[data-header]");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // ano no rodapé
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // índice "Nesta página": destaca a seção visível
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (links.length && "IntersectionObserver" in window) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var visible = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
      var first = links.find(function (a) { return visible[a.getAttribute("href").slice(1)]; });
      if (!first) {
        var top = document.getElementById(links[0].getAttribute("href").slice(1));
        if (top && top.getBoundingClientRect().top > 0) first = links[0]; else return;
      }
      links.forEach(function (a) { a.removeAttribute("aria-current"); });
      first.setAttribute("aria-current", "true");
    }, { rootMargin: "-20% 0px -60% 0px" });
    Object.keys(byId).forEach(function (id) {
      var s = document.getElementById(id);
      if (s) io.observe(s);
    });
  }
})();
