"""Informe HTML y PDF, en inglés y español, a partir del JSON de una auditoría."""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

from jinja2 import Environment, select_autoescape

from .rules import SEVERITY_ORDER, meta

DISCLAIMER_EN = "This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance."
DISCLAIMER_ES = "Este informe documenta hallazgos de conformidad en un momento dado. No es una certificación legal ni una garantía de cumplimiento."

T = {
    "en": {"lang": "en", "title": "Accessibility audit", "standard": "Standard: WCAG 2.2 Level AA (also the web baseline of EN 301 549 V4.1.1). Relevant to the ADA (US) and the European Accessibility Act (EU).",
           "summary": "Executive summary", "pages": "Pages audited", "states": "States tested", "rules": "Issue types", "inst": "Instances",
           "sev": {"critical": "Critical", "serious": "Serious", "moderate": "Moderate", "minor": "Minor"},
           "findings": "Findings by WCAG criterion", "none": "No automated findings. Complete the manual checklist below before declaring conformance.",
           "where": "Where", "found_in": "Found in state", "fix": "Suggested fix", "example": "Example", "crit": "WCAG",
           "manual": "Manual checks (automated tools cannot judge these)", "method": "Method and limits",
           "method_txt": "Each page was loaded in Chromium and tested with axe-core 4.14 plus custom checks for focus visibility, focus management in dialogs, moving content, captions, language of parts, keyboard-only controls, dragging alternatives, cognitive tests and error association. Interactive states (open menu, open dialog, form with errors) were tested separately. Automated tools find part of the barriers; the manual checklist covers the rest.",
           "top": "Most urgent", "made": "Audit by Jeremy López · Jeiperd Solutions", "back": "Back to case study", "other": "Versión en español", "pdf": "Download PDF", "theme": "Dark / light", "skip": "Skip to content",
           "checks": ["Complete the main task (find a product, add to cart, check out) using only the keyboard.",
                      "Focus order follows the visual order and focus is always visible.",
                      "Screen reader pass with NVDA + Firefox and VoiceOver + Safari: names, roles, states, announcements.",
                      "Zoom to 200% and 400%: no content lost, no horizontal scrolling at 320 CSS px (reflow).",
                      "Text spacing override (line height 1.5, letter spacing 0.12em): nothing overlaps or is cut.",
                      "Alt text quality: images describe their purpose, decorative images are hidden.",
                      "Captions are accurate and synchronized; transcript available.",
                      "Spanish content: alt text, captions and plain language reviewed by a native speaker.",
                      "Error messages explain how to fix the problem; nothing is cleared on error.",
                      "No content flashes more than three times per second; motion can be paused.",
                      "Touch targets are at least 24×24 px on mobile; no gesture requires dragging only.",
                      "Help and contact options appear in the same place on every page (3.2.6)."]},
    "es": {"lang": "es", "title": "Auditoría de accesibilidad", "standard": "Norma: WCAG 2.2 nivel AA (también la base web de la EN 301 549 V4.1.1). Relevante para la ADA (EE. UU.) y la Ley Europea de Accesibilidad (UE).",
           "summary": "Resumen ejecutivo", "pages": "Páginas auditadas", "states": "Estados probados", "rules": "Tipos de problema", "inst": "Instancias",
           "sev": {"critical": "Crítico", "serious": "Grave", "moderate": "Moderado", "minor": "Menor"},
           "findings": "Hallazgos por criterio WCAG", "none": "Sin hallazgos automáticos. Completa la lista de revisión manual antes de declarar conformidad.",
           "where": "Dónde", "found_in": "Estado", "fix": "Arreglo sugerido", "example": "Ejemplo", "crit": "WCAG",
           "manual": "Revisión manual (las herramientas automáticas no pueden juzgar esto)", "method": "Método y límites",
           "method_txt": "Cada página se cargó en Chromium y se probó con axe-core 4.14 más comprobaciones propias de foco visible, manejo del foco en diálogos, contenido en movimiento, subtítulos, idioma de fragmentos, controles solo con ratón, alternativas al arrastre, pruebas cognitivas y asociación de errores. Los estados interactivos (menú abierto, diálogo abierto, formulario con errores) se probaron aparte. Las herramientas automáticas encuentran una parte de las barreras; la revisión manual cubre el resto.",
           "top": "Lo más urgente", "made": "Auditoría de Jeremy López · Jeiperd Solutions", "back": "Volver al caso de estudio", "other": "English version", "pdf": "Descargar PDF", "theme": "Oscuro / claro", "skip": "Saltar al contenido",
           "checks": ["Completar la tarea principal (buscar un producto, añadirlo al carrito, pagar) solo con teclado.",
                      "El orden del foco sigue el orden visual y el foco siempre se ve.",
                      "Prueba con lector de pantalla NVDA + Firefox y VoiceOver + Safari: nombres, roles, estados, anuncios.",
                      "Zoom al 200 % y 400 %: no se pierde contenido ni hay desplazamiento horizontal a 320 px CSS (reflow).",
                      "Espaciado de texto (interlineado 1,5, espaciado 0,12em): nada se superpone ni se corta.",
                      "Calidad del texto alternativo: las imágenes describen su función y las decorativas están ocultas.",
                      "Los subtítulos son exactos y sincronizados; hay transcripción.",
                      "Contenido en español: alt, subtítulos y lenguaje claro revisados por hablante nativo.",
                      "Los mensajes de error explican cómo corregir; no se borra lo escrito al fallar.",
                      "Nada parpadea más de tres veces por segundo; el movimiento se puede pausar.",
                      "Los objetivos táctiles miden al menos 24×24 px en móvil; ningún gesto exige solo arrastrar.",
                      "La ayuda y el contacto aparecen en el mismo lugar en todas las páginas (3.2.6)."]},
}

TEMPLATE = """<!doctype html>
<html lang="{{ t.lang }}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ t.title }} · {{ site_name }}</title><meta name="robots" content="noindex"><link rel="icon" href="{{ rel }}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{{ rel }}case.css"><script src="{{ rel }}site.js" defer></script></head>
<body><a class="skip" href="#main">{{ t.skip }}</a>
<div class="wrap"><header class="top"><a class="brand" href="{{ rel }}{{ 'es/' if t.lang == 'es' else '' }}">WCAG Auditor</a>
<nav aria-label="Report"><a class="chip" href="{{ other_href }}" lang="{{ 'es' if t.lang == 'en' else 'en' }}">{{ t.other }}</a><a class="chip" href="{{ pdf_href }}">{{ t.pdf }}</a><button class="theme-btn" id="theme" type="button">{{ t.theme }}</button></nav></header></div>
<main id="main" class="wrap">
<div class="hero"><p class="kicker">{{ t.title }} · {{ date }}</p><h1>{{ site_name }}</h1><p class="lede">{{ t.standard }}</p></div>
<section aria-labelledby="sum"><h2 id="sum">{{ t.summary }}</h2>
<div class="score"><div><div class="n">{{ pages|length }}</div><div class="l">{{ t.pages }}</div></div>
<div><div class="n">{{ states }}</div><div class="l">{{ t.states }}</div></div>
<div><div class="n">{{ groups|length }}</div><div class="l">{{ t.rules }}</div></div>
<div class="hl"><div class="n">{{ instances }}</div><div class="l">{{ t.inst }}</div></div></div>
{% if groups %}<p>{% for sev, n in by_sev %}<span class="pill {{ sev }}">{{ t.sev[sev] }}: {{ n }}</span> {% endfor %}</p>
<h3>{{ t.top }}</h3><ol>{% for g in groups[:3] %}<li>{{ g.title }} ({{ g.wcag }})</li>{% endfor %}</ol>{% else %}<p class="pill good">{{ t.none }}</p>{% endif %}
</section>
<section aria-labelledby="fnd"><h2 id="fnd">{{ t.findings }}</h2>
{% for g in groups %}<article class="finding {{ g.impact }}"><h3>{{ g.title }}</h3>
<p class="meta"><span class="pill {{ g.impact }}">{{ t.sev[g.impact] }}</span><span class="mono">{{ t.crit }} {{ g.wcag }}</span><span class="mono">{{ g.rule }}</span><span>{{ t.inst }}: {{ g.count }}</span><span>{{ t.where }}: {{ g.pages|join(', ') }}</span><span>{{ t.found_in }}: {{ g.states|join(', ') }}</span></p>
{% if g.screenshot %}<img class="shot" src="{{ g.screenshot }}" alt="{{ g.title }}: {{ g.pages[0] }}" loading="lazy">{% endif %}
<p><strong>{{ t.example }}:</strong></p><pre><code>{{ g.example }}</code></pre>
<p><strong>{{ t.fix }}:</strong> {{ g.fix }}</p>{% if g.code %}<pre><code>{{ g.code }}</code></pre>{% endif %}</article>
{% else %}<p>{{ t.none }}</p>{% endfor %}
</section>
<section aria-labelledby="man"><h2 id="man">{{ t.manual }}</h2><ul class="checklist">
{% for c in t.checks %}<li><input type="checkbox" id="chk-{{ loop.index }}"><label for="chk-{{ loop.index }}">{{ c }}</label></li>{% endfor %}</ul></section>
<section aria-labelledby="met"><h2 id="met">{{ t.method }}</h2><p>{{ t.method_txt }}</p>
<p class="disclaimer">{{ disclaimer_en }}{% if t.lang == 'es' %}<br><span lang="es">{{ disclaimer_es }}</span>{% endif %}</p></section>
</main><footer class="wrap"><p>{{ t.made }} · <a href="{{ rel }}{{ 'es/' if t.lang == 'es' else '' }}">{{ t.back }}</a></p></footer></body></html>"""


def group(result: dict, lang: str) -> list[dict]:
    g = defaultdict(lambda: {"pages": [], "states": set(), "count": 0, "screenshot": None, "example": ""})
    for p in result["pages"]:
        for f in p["findings"]:
            x = g[f["rule"]]
            x.update(rule=f["rule"], impact=f["impact"], wcag=", ".join(f["wcag"]), help=f["help"])
            if p["name"] not in x["pages"]:
                x["pages"].append(p["name"])
            x["count"] += len(f["nodes"])
            x["states"].update(n.get("state", "base") for n in f["nodes"])
            x["screenshot"] = x["screenshot"] or f.get("screenshot")
            # data-seed es solo la marca interna de la demo; no se muestra al cliente.
            x["example"] = x["example"] or (re.sub(r'\s*data-seed="[^"]*"', "", f["nodes"][0]["html"]) if f["nodes"] else "")
    out = []
    for x in g.values():
        m = meta(x["rule"], lang, x["help"])
        out.append({**x, **m, "states": sorted(x["states"])})
    return sorted(out, key=lambda x: (SEVERITY_ORDER.get(x["impact"], 9), -x["count"]))


def render(result: dict, lang: str, site_name: str, rel: str, other_href: str, pdf_href: str) -> str:
    groups = group(result, lang)
    sev = defaultdict(int)
    for x in groups:
        sev[x["impact"]] += x["count"]
    states = len({n.get("state", "base") for p in result["pages"] for f in p["findings"] for n in f["nodes"]} | {"base", "keyboard"})
    env = Environment(autoescape=select_autoescape(default=True))
    return env.from_string(TEMPLATE).render(
        t=T[lang], site_name=site_name, rel=rel, other_href=other_href, pdf_href=pdf_href, date=result["started"][:10],
        pages=result["pages"], groups=groups, instances=sum(x["count"] for x in groups), states=states,
        by_sev=sorted(sev.items(), key=lambda kv: SEVERITY_ORDER.get(kv[0], 9)), disclaimer_en=DISCLAIMER_EN, disclaimer_es=DISCLAIMER_ES)


def write_reports(result: dict, out_dir: Path, site_name: str, rel: str) -> list[Path]:
    """Escribe en.html, es.html y sus PDF en out_dir. rel = ruta relativa a case.css/site.js."""
    from playwright.sync_api import sync_playwright

    out_dir.mkdir(parents=True, exist_ok=True)
    files = []
    for lang in ("en", "es"):
        pdf_name = f"audit-{lang}.pdf" if lang == "en" else f"auditoria-{lang}.pdf"
        html = render(result, lang, site_name, rel, "es.html" if lang == "en" else "en.html", pdf_name)
        p = out_dir / f"{lang}.html"
        p.write_text(html, encoding="utf-8")
        files.append(p)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page()
        for lang in ("en", "es"):
            page.emulate_media(color_scheme="light", media="print")
            page.goto((out_dir / f"{lang}.html").as_uri(), wait_until="networkidle")
            pdf = out_dir / (f"audit-{lang}.pdf" if lang == "en" else f"auditoria-{lang}.pdf")
            page.pdf(path=str(pdf), format="Letter", print_background=True, margin={"top": "14mm", "bottom": "14mm", "left": "12mm", "right": "12mm"})
            files.append(pdf)
        b.close()
    return files
