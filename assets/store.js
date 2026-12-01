// Casa Tamarindo (demo). Un solo script para las dos versiones; body[data-v] = "antes" | "despues".
// Sin pagos reales ni peticiones a terceros. El carrito vive en localStorage.
(function () {
  "use strict";
  var V = document.body.getAttribute("data-v");
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function getCart() { try { return JSON.parse(localStorage.getItem("ct-cart") || "[]"); } catch (e) { return []; } }
  function setCart(c) { try { localStorage.setItem("ct-cart", JSON.stringify(c)); } catch (e) {} }
  function addToCart(el, qty) {
    var c = getCart();
    var id = el.getAttribute("data-id");
    var item = c.filter(function (x) { return x.id === id; })[0];
    if (item) item.qty += qty; else c.push({ id: id, name: el.getAttribute("data-name"), price: +el.getAttribute("data-price"), qty: qty });
    setCart(c);
    var st = $("#cart-status");
    if (st) {
      st.textContent = "";
      var t = document.createTextNode(el.getAttribute("data-name") + " added to cart. ");
      var a = document.createElement("a"); a.href = "checkout.html"; a.textContent = "Go to checkout";
      st.appendChild(t); st.appendChild(a);
    }
    $$(".cart-count").forEach(function (n) { n.textContent = c.reduce(function (s, x) { return s + x.qty; }, 0); });
  }
  $$(".cart-count").forEach(function (n) { n.textContent = getCart().reduce(function (s, x) { return s + x.qty; }, 0); });

  $$("[data-go]").forEach(function (b) { b.addEventListener("click", function () { location.href = b.getAttribute("data-go"); }); });

  // Menú
  if (V === "despues") {
    $$("button[aria-controls][aria-expanded]").forEach(function (b) {
      var menu = document.getElementById(b.getAttribute("aria-controls"));
      b.addEventListener("click", function () {
        var open = b.getAttribute("aria-expanded") === "true";
        b.setAttribute("aria-expanded", String(!open)); menu.hidden = open;
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && b.getAttribute("aria-expanded") === "true") { b.setAttribute("aria-expanded", "false"); menu.hidden = true; b.focus(); }
      });
    });
  } else {
    $$("[data-menu-trigger]").forEach(function (t) {
      var menu = document.getElementById(t.getAttribute("data-menu-trigger"));
      t.addEventListener("click", function () { menu.hidden = !menu.hidden; });
    });
  }

  // Carrusel
  var car = $(".carousel");
  if (car) {
    var slides = $$(".slide", car), i = 0, timer = null;
    var show = function (n) { i = (n + slides.length) % slides.length; slides.forEach(function (s, k) { s.hidden = k !== i; }); var c = $("#slide-count"); if (c) c.textContent = "Slide " + (i + 1) + " of " + slides.length; };
    var play = function () { timer = setInterval(function () { show(i + 1); }, V === "antes" ? 2500 : 5000); };
    show(0);
    if (V === "antes") { play(); }
    else {
      var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      var pause = $("#car-pause");
      var setPlaying = function (on) { if (on) { play(); } else { clearInterval(timer); timer = null; } pause.textContent = on ? "Pause" : "Play"; pause.setAttribute("aria-label", on ? "Pause slideshow" : "Play slideshow"); };
      if (!reduce) setPlaying(true); else setPlaying(false);
      pause.addEventListener("click", function () { setPlaying(!timer); });
      $("#car-prev").addEventListener("click", function () { show(i - 1); });
      $("#car-next").addEventListener("click", function () { show(i + 1); });
      car.addEventListener("focusin", function () { if (timer) setPlaying(false); });
    }
  }

  // Modal de boletín
  var opener = $("[data-open-modal]");
  if (opener) {
    if (V === "despues") {
      var dlg = $("#newsletter");
      opener.addEventListener("click", function () { dlg.showModal(); });
      $("#nl-close").addEventListener("click", function () { dlg.close(); });
      $("#nl-form").addEventListener("submit", function (e) { e.preventDefault(); $("#nl-msg").textContent = "Thanks! This is a demo, nothing was sent."; });
    } else {
      var fake = $("#newsletter");
      opener.addEventListener("click", function () { fake.hidden = false; });
      $("#nl-close").addEventListener("click", function () { fake.hidden = true; });
    }
  }

  // Galería
  $$(".thumbs button").forEach(function (b) {
    b.addEventListener("click", function () {
      var main = $("#main-img");
      main.src = b.getAttribute("data-src");
      if (V === "despues") {
        main.alt = b.getAttribute("data-alt");
        $$(".thumbs button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      }
    });
  });

  // Cantidad
  var qtyInput = $("#qty");
  if (V === "despues" && qtyInput) {
    $("#qty-minus").addEventListener("click", function () { qtyInput.value = Math.max(1, (+qtyInput.value || 1) - 1); });
    $("#qty-plus").addEventListener("click", function () { qtyInput.value = Math.min(10, (+qtyInput.value || 1) + 1); });
  }
  var drag = $(".drag");
  var dragQty = 1;
  if (drag) {
    var knob = $(".knob", drag);
    var moving = false;
    drag.addEventListener("pointerdown", function () { moving = true; });
    window.addEventListener("pointerup", function () { moving = false; });
    drag.addEventListener("pointermove", function (e) {
      if (!moving) return;
      var r = drag.getBoundingClientRect(); var x = Math.max(0, Math.min(r.width - 44, e.clientX - r.left - 22));
      knob.style.left = (x + 4) + "px"; dragQty = 1 + Math.round(x / (r.width - 44) * 9); $("#drag-val").textContent = dragQty;
    });
  }

  // Añadir al carrito
  $$("[data-add]").forEach(function (b) {
    b.addEventListener("click", function () { addToCart(b, qtyInput ? (+qtyInput.value || 1) : drag ? dragQty : 1); });
  });

  // Checkout
  var form = $("#checkout");
  if (form) {
    var cart = getCart();
    var sum = $("#summary");
    if (sum) sum.textContent = cart.length ? cart.map(function (x) { return x.qty + " × " + x.name; }).join(", ") + " — $" + cart.reduce(function (s, x) { return s + x.qty * x.price; }, 0).toFixed(2) : "Your cart is empty (demo).";
    var puzzleDone = false;
    var piece = $(".puzzle .piece");
    if (piece) piece.addEventListener("pointerdown", function () { puzzleDone = true; piece.style.transform = "translateX(160px)"; });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = [];
      $$("[data-required]", form).forEach(function (f) {
        var ok = f.type === "radio" ? !!$("input[name='" + f.name + "']:checked", form) : f.value.trim() !== "" && (f.type !== "email" || /.+@.+\..+/.test(f.value));
        if (V === "despues") {
          var errEl = document.getElementById(f.getAttribute("data-err"));
          if (f.type !== "radio") f.setAttribute("aria-invalid", String(!ok));
          errEl.textContent = ok ? "" : f.getAttribute("data-msg");
        }
        if (!ok) bad.push(f);
      });
      if (V === "despues") {
        var box = $("#err-summary"), list = $("#err-list");
        list.textContent = "";
        if (bad.length) {
          bad.forEach(function (f) {
            var li = document.createElement("li"), a = document.createElement("a");
            a.href = "#" + f.id; a.textContent = f.getAttribute("data-msg");
            li.appendChild(a); list.appendChild(li);
          });
          box.hidden = false; box.focus(); return;
        }
        box.hidden = true;
      } else {
        var out = $("#errors");
        if (bad.length || !puzzleDone) { out.textContent = "Please fix the fields in red" + (puzzleDone ? "" : " and complete the puzzle"); return; }
      }
      form.hidden = true;
      var ok = $("#confirm"); ok.hidden = false; ok.focus();
      setCart([]);
    });
  }
})();
