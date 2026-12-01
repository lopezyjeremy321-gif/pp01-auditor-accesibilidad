// Tema claro/oscuro y checklist manual del informe (se guarda en este navegador). Sin scripts en línea.
(function () {
  var root = document.documentElement;
  try { var t = localStorage.getItem("theme"); if (t === "dark" || t === "light") root.setAttribute("data-theme", t); } catch (e) {}
  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("theme");
    if (btn) btn.addEventListener("click", function () {
      var dark = root.getAttribute("data-theme") === "dark" || (!root.getAttribute("data-theme") && matchMedia("(prefers-color-scheme: dark)").matches);
      var next = dark ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
    });
    var key = "checklist:" + location.pathname;
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || "{}"); } catch (e) {}
    Array.prototype.forEach.call(document.querySelectorAll(".checklist input[type=checkbox]"), function (c) {
      c.checked = !!saved[c.id];
      c.addEventListener("change", function () { saved[c.id] = c.checked; try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {} });
    });
  });
})();
