// Comprobaciones propias (jp-*) para lo que axe-core no cubre. Se inyecta en la página auditada.
// Devuelven nodos {target, html, seeds}. Heurísticas: cada hallazgo se confirma en la revisión manual.
(() => {
  const visible = (el) => {
    if (!el || !el.getClientRects().length) return false;
    const s = getComputedStyle(el);
    return s.visibility !== "hidden" && s.display !== "none" && +s.opacity !== 0;
  };
  const cssPath = (el) => {
    if (el.id) return "#" + CSS.escape(el.id);
    const parts = [];
    while (el && el.nodeType === 1 && el !== document.documentElement) {
      let sel = el.tagName.toLowerCase();
      if (el.id) { parts.unshift("#" + CSS.escape(el.id)); break; }
      const sib = Array.from(el.parentNode.children).filter((x) => x.tagName === el.tagName);
      if (sib.length > 1) sel += `:nth-of-type(${sib.indexOf(el) + 1})`;
      parts.unshift(sel);
      el = el.parentElement;
    }
    return parts.length ? parts.join(" > ") : "html";
  };
  const seedsOf = (el) => {
    const out = [];
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const s = n.getAttribute("data-seed");
      if (s) out.push(...s.split(/\s+/));
    }
    return out;
  };
  const node = (el) => ({ target: cssPath(el), html: el.outerHTML.slice(0, 300), seeds: seedsOf(el) });
  const focusableSel = "a[href], button, input:not([type=hidden]), select, textarea, [tabindex]:not([tabindex='-1']), summary, video[controls]";

  const ES = ["el", "la", "los", "las", "de", "del", "y", "que", "en", "con", "por", "para", "una", "un", "se", "nuestras", "nuestros", "cada", "su", "sus", "es", "al", "directamente", "hecho", "hechas"];
  const EN = ["the", "and", "of", "to", "in", "with", "for", "is", "our", "each", "your", "every", "by", "on", "are", "from", "it", "this", "that", "be", "made"];
  const detectLang = (text) => {
    const words = text.toLowerCase().match(/[a-záéíóúñü]+/g) || [];
    if (words.length < 8) return null;
    const es = words.filter((w) => ES.includes(w)).length, en = words.filter((w) => EN.includes(w)).length;
    if (es >= 3 && es > en * 2) return "es";
    if (en >= 3 && en > es * 2) return "en";
    return null;
  };

  window.__jp = {
    seedsOfTarget(sel) {
      try { const el = document.querySelector(sel); return el ? seedsOf(el) : []; } catch (e) { return []; }
    },
    nodeOf(el) { return node(el); },

    tableHeaders() {
      return Array.from(document.querySelectorAll("table")).filter((t) => visible(t) && !/^(presentation|none)$/.test(t.getAttribute("role") || "") && !t.querySelector("th, [role=columnheader], [role=rowheader]") && t.rows.length > 1).map(node);
    },

    videoCaptions() {
      return Array.from(document.querySelectorAll("video")).filter((v) => !v.querySelector("track[kind=captions], track[kind=subtitles]")).map(node);
    },

    langParts() {
      const pageLang = (document.documentElement.getAttribute("lang") || "").slice(0, 2).toLowerCase();
      const blocks = Array.from(document.querySelectorAll("p, li, h1, h2, h3, h4, h5, h6, td, blockquote, figcaption")).filter(visible);
      const counts = {};
      blocks.forEach((b) => { const l = detectLang(b.innerText); if (l) counts[l] = (counts[l] || 0) + 1; });
      const majority = Object.keys(counts).sort((a, b) => counts[b] - counts[a])[0];
      const base = pageLang || majority;
      return blocks.filter((b) => {
        const l = detectLang(b.innerText);
        if (!l) return false;
        const holder = b.closest("[lang]");
        const eff = holder && holder !== document.documentElement ? holder.getAttribute("lang").slice(0, 2).toLowerCase() : base;
        return eff && l !== eff;
      }).map(node);
    },

    radioGroup() {
      const groups = {};
      document.querySelectorAll("input[type=radio]").forEach((r) => { if (visible(r)) (groups[r.name || "_"] = groups[r.name || "_"] || []).push(r); });
      const out = [];
      Object.values(groups).forEach((rs) => {
        if (rs.length < 2) return;
        const r = rs[0];
        const fs = r.closest("fieldset");
        const okFs = fs && fs.querySelector("legend") && fs.querySelector("legend").innerText.trim();
        const grp = r.closest("[role=radiogroup], [role=group]");
        const okGrp = grp && (grp.getAttribute("aria-label") || grp.getAttribute("aria-labelledby"));
        if (!okFs && !okGrp) out.push(node(r.parentElement.parentElement || r));
      });
      return out;
    },

    keyboard() {
      return Array.from(document.querySelectorAll("div, span, li, img, p, td, section")).filter((el) => {
        if (!visible(el) || getComputedStyle(el).cursor !== "pointer") return false;
        if (el.closest("a, button, label, summary, select, [role=button][tabindex], [role=link][tabindex]")) return false;
        if (el.matches(focusableSel) || el.querySelector(focusableSel)) return false;
        if (el.parentElement && getComputedStyle(el.parentElement).cursor === "pointer" && !el.parentElement.matches(focusableSel)) return false;
        return true;
      }).map(node);
    },

    dragAlternative() {
      return Array.from(document.querySelectorAll("*")).filter((el) => {
        if (!visible(el)) return false;
        const c = getComputedStyle(el).cursor;
        if (!(c === "grab" || c === "grabbing" || el.getAttribute("draggable") === "true")) return false;
        if (el.parentElement && getComputedStyle(el.parentElement).cursor === c) return false;
        // La alternativa debe estar junto al control (mismo contenedor inmediato).
        const box = el.parentElement;
        const alts = Array.from((box || document).querySelectorAll("button, input, select")).filter((x) => x !== el && !el.contains(x) && visible(x) && x.type !== "submit");
        return alts.length === 0;
      }).map(node);
    },

    cognitiveAuth() {
      const re = /(drag|slide|arrastr\w*|desliz\w*)[^.]{0,50}(piece|puzzle|pieza|rompecabezas|verify|human|humano)|complete the puzzle|select all (images|squares)|resuelve el rompecabezas/i;
      const hits = [];
      document.querySelectorAll("body *").forEach((el) => {
        if (!visible(el) || el.children.length > 3) return;
        const own = Array.from(el.childNodes).filter((n) => n.nodeType === 3).map((n) => n.textContent).join(" ");
        if (re.test(own)) hits.push(el.parentElement || el);
      });
      return hits.map(node);
    },

    formErrors() {
      const controls = Array.from(document.querySelectorAll("input, select, textarea"));
      const referenced = new Set();
      controls.forEach((c) => ["aria-describedby", "aria-errormessage"].forEach((a) => (c.getAttribute(a) || "").split(/\s+/).forEach((id) => id && referenced.add(id))));
      const fsRefs = Array.from(document.querySelectorAll("fieldset[aria-describedby]")).flatMap((f) => f.getAttribute("aria-describedby").split(/\s+/));
      fsRefs.forEach((id) => referenced.add(id));
      const cands = Array.from(document.querySelectorAll("[class*=err], [role=alert], .error, .invalid-feedback")).filter((el) =>
        visible(el) && el.innerText.trim() && !el.querySelector("a[href^='#']") && !el.closest("[role=alert] a"));
      return cands.filter((el) => {
        if (el.id && referenced.has(el.id)) return false;
        if (el.closest("[id]") && referenced.has(el.closest("[id]").id)) return false;
        if (el.innerText.trim() === "*") return false;
        return true;
      }).map(node);
    },

    carouselCandidates() {
      const all = Array.from(document.querySelectorAll("[aria-roledescription=carousel], [class*=carousel], [class*=slideshow], [class*=slider], [id*=carousel]")).filter(visible);
      return all.filter((el) => !all.some((o) => o !== el && o.contains(el))).map(cssPath);
    },
    carouselSignature(sel) {
      const el = document.querySelector(sel);
      if (!el) return "";
      return Array.from(el.querySelectorAll("*")).map((x) => (visible(x) ? "1" : "0")).join("") + "|" + el.innerText.slice(0, 200);
    },
    carouselHasPause(sel) {
      const el = document.querySelector(sel);
      return !!el && Array.from(el.querySelectorAll("button, [role=button]")).some((b) => /pause|stop|pausar|detener|play/i.test((b.getAttribute("aria-label") || "") + " " + b.innerText));
    },
    carouselNode(sel) { const el = document.querySelector(sel); return el ? node(el) : null; },

    focusState() {
      const el = document.activeElement;
      if (!el || el === document.body) return null;
      const s = getComputedStyle(el);
      return { node: node(el), outline: s.outlineStyle !== "none" && parseFloat(s.outlineWidth) > 0, shadow: s.boxShadow !== "none",
               look: [s.backgroundColor, s.color, s.borderColor, s.textDecorationLine].join("|") };
    },
    looksAll() {
      const out = {};
      document.querySelectorAll(focusableSel).forEach((el) => {
        const s = getComputedStyle(el);
        out[cssPath(el)] = [s.backgroundColor, s.color, s.borderColor, s.textDecorationLine].join("|");
      });
      return out;
    },
    lookOf(sel) {
      const el = document.querySelector(sel);
      if (!el) return "";
      const s = getComputedStyle(el);
      return [s.backgroundColor, s.color, s.borderColor, s.textDecorationLine].join("|");
    },

    openLayer() {
      const cands = Array.from(document.querySelectorAll("dialog[open], [role=dialog], [role=alertdialog], [aria-modal=true], body *")).filter((el) => {
        if (!visible(el)) return false;
        if (el.matches("dialog[open], [role=dialog], [role=alertdialog], [aria-modal=true]")) return true;
        const s = getComputedStyle(el), r = el.getBoundingClientRect();
        return s.position === "fixed" && r.width >= innerWidth * 0.6 && r.height >= innerHeight * 0.6;
      });
      return cands.length ? cssPath(cands[0]) : null;
    },
    focusInside(sel) {
      const el = document.querySelector(sel);
      return !!el && el.contains(document.activeElement);
    },
    // El foco "escapa" si cae en otro elemento de la página detrás del diálogo.
    // Ir al navegador (activeElement = body) es lo que hace <dialog> nativo y es correcto.
    focusEscaped(sel) {
      const el = document.querySelector(sel), ae = document.activeElement;
      return !!el && !!ae && ae !== document.body && ae !== document.documentElement && !el.contains(ae);
    },
  };
})();
