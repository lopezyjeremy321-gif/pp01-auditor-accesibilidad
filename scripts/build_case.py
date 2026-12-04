"""Caso de estudio (EN en /, ES en /es/) e informes antes/después a partir de verificacion/*.json.
Uso: python scripts/build_case.py   (antes: store/build_store.py y scripts/verify.py)"""
import json
import shutil
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from auditor.report import DISCLAIMER_EN, DISCLAIMER_ES, write_reports  # noqa: E402
from store.seeded import SEEDED  # noqa: E402

SITE = ROOT / "site"
VER = ROOT / "verificacion"
BASE_URL = "https://pp01-wcag-auditor.vercel.app"
CAL = "https://cal.com/viralclip-studio/15min"

ES_DESC = {
    "F01": "La página no declara idioma", "F02": "Logo sin texto alternativo", "F03": "Botón de carrito solo con icono, sin nombre",
    "F04": "Subtítulo del inicio con bajo contraste", "F05": "Carrusel que rota sin poder pausarlo", "F06": "Imagen del carrusel sin alt",
    "F07": "El modal del boletín no mueve ni retiene el foco", "F08": "Botón de cerrar del modal sin nombre", "F09": "Campo de email sin etiqueta",
    "F10": "Iconos sociales sin nombre", "F11": "Contenido fuera de las regiones", "F12": "Contorno de foco eliminado en todo el sitio",
    "F13": "tabindex positivo rompe el orden", "F14": "Párrafo en español sin lang=es", "F15": "Encabezados saltan de h1 a h4",
    "F16": "role=menu con enlaces simples", "F17": "Iconos sociales de 14 px muy juntos", "F18": "Encabezado vacío como espaciador",
    "F19": "Casillas de filtro sin etiqueta", "F20": "Lista de orden sin etiqueta", "F21": "Imágenes de productos sin alt",
    "F22": "Precios con bajo contraste", "F23": "Tabla de tallas sin encabezados", "F24": "Botones 'Add' hechos con div, sin teclado",
    "F25": "Lista con hijos div", "F26": "Enlace enfocable dentro de aria-hidden", "F27": "Miniaturas de galería sin nombre",
    "F28": "Video sin subtítulos", "F29": "La cantidad solo se cambia arrastrando", "F30": "aria-pressed con valor inválido",
    "F31": "iframe de la guía sin título", "F32": "El viewport bloquea el zoom", "F33": "Descripción con bajo contraste",
    "F34": "Campos del pago sin etiqueta", "F35": "Errores no asociados a sus campos", "F36": "Rompecabezas obligatorio para pagar",
    "F37": "Valor de autocomplete inválido", "F38": "Página sin título", "F39": "Opciones de envío sin etiqueta de grupo",
    "F40": "Botón 'Place order' con bajo contraste",
}

T = {
    "en": {
        "title": "WCAG 2.2 audit & remediation: 40 barriers found and fixed",
        "desc": "Case study: an automated + manual WCAG 2.2 AA audit of a demo store with 40 seeded barriers. Before/after stores, bilingual reports, keyboard-only checkout test.",
        "skip": "Skip to content", "other": "Español", "theme": "Dark / light", "kicker": "Accessibility · case study · demo data",
        "h1": "40 barriers in. <span class=\"mark\">{found} found.</span> {after} left.",
        "lede": "I built a fictional Dominican crafts store, broke it in 40 realistic ways, then built the tool that finds the barriers and the fixed version that passes. Everything below was measured by a script, not estimated.",
        "s1": "seeded barriers detected", "s2": "detection rate", "s3": "issues left after the fix", "s4": "keyboard-only checkout",
        "pass": "passes", "fail": "fails",
        "before": "Before", "after": "After", "before_t": "The broken store", "after_t": "The fixed store",
        "before_d": "{bi} instances of {br} issue types across 4 pages and their interactive states. Try buying a vase with only the Tab key.",
        "after_d": "Same design, same content. {ai} automated findings, full purchase with the keyboard, captions in EN and ES, no CAPTCHA puzzle.",
        "open_store": "Open the store", "report_en": "Report (EN)", "report_es": "Informe (ES)", "pdf": "PDF",
        "why": "Why store owners care", "why_items": [
            ("UsableNet counted 5,114 digital accessibility lawsuits in the US in 2025, about 64% against companies under $25M in revenue.", "https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text"),
            ("The European Accessibility Act applies since 28 June 2025 to B2C e-commerce; only micro-enterprises providing services (under 10 staff and €2M) are exempt.", "https://eur-lex.europa.eu/eli/dir/2019/882/oj"),
            ("The FTC fined accessiBe $1M in 2025 for claiming its overlay made sites WCAG compliant. Overlays are not a fix.", "https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million")],
        "how": "How the auditor works", "steps": [
            ("Crawl pages and states", "Playwright opens each page, then the menu, the dialog and the form with errors, because many barriers only exist in those states."),
            ("axe-core + 11 custom checks", "axe-core covers the rule-based part; custom checks cover focus visibility, focus in dialogs, moving content, captions, language of parts, dragging and cognitive tests."),
            ("Evidence and fixes", "Every finding gets a screenshot, the failing HTML, the WCAG criterion and a code fix, in English and Spanish."),
            ("Manual pass and monitoring", "A 12-point manual checklist (keyboard, NVDA/VoiceOver, zoom, reflow) and a weekly re-audit that flags regressions.")],
        "table": "The 40 seeded barriers", "c_id": "ID", "c_wcag": "WCAG", "c_desc": "Barrier", "c_page": "Page", "c_det": "Detected",
        "yes": "found", "no": "missed",
        "limits": "Honest limits", "limits_txt": "I seeded these barriers and built the detector, so 100% here is a best case. On real sites automated tools find only part of the problems, which is why every audit includes the manual checklist and a screen reader pass.",
        "cta_h": "Want this for your store?", "cta_t": "I audit, fix and monitor WCAG 2.2 AA for e-commerce sites in English and Spanish.", "cta": "Book a 15-minute call",
        "foot": "Casa Tamarindo is a fictional store. No real customer data was used.",
    },
    "es": {
        "title": "Auditoría y corrección WCAG 2.2: 40 barreras encontradas y resueltas",
        "desc": "Caso de estudio: auditoría WCAG 2.2 AA automática + manual de una tienda demo con 40 barreras sembradas. Tienda antes/después, informes bilingües y prueba de compra solo con teclado.",
        "skip": "Saltar al contenido", "other": "English", "theme": "Oscuro / claro", "kicker": "Accesibilidad · caso de estudio · datos demo",
        "h1": "40 barreras dentro. <span class=\"mark\">{found} encontradas.</span> Quedan {after}.",
        "lede": "Construí una tienda ficticia de artesanía dominicana, la rompí de 40 formas reales y después construí la herramienta que encuentra las barreras y la versión corregida que pasa. Todo lo de abajo lo midió un script; nada es estimado.",
        "s1": "barreras sembradas detectadas", "s2": "tasa de detección", "s3": "problemas tras corregir", "s4": "compra solo con teclado",
        "pass": "funciona", "fail": "falla",
        "before": "Antes", "after": "Después", "before_t": "La tienda rota", "after_t": "La tienda corregida",
        "before_d": "{bi} instancias de {br} tipos de problema en 4 páginas y sus estados interactivos. Intenta comprar un jarrón solo con la tecla Tab.",
        "after_d": "Mismo diseño y contenido. {ai} hallazgos automáticos, compra completa con teclado, subtítulos en EN y ES, sin rompecabezas CAPTCHA.",
        "open_store": "Abrir la tienda", "report_en": "Report (EN)", "report_es": "Informe (ES)", "pdf": "PDF",
        "why": "Por qué le importa al dueño de la tienda", "why_items": [
            ("UsableNet contó 5.114 demandas de accesibilidad digital en EE. UU. en 2025; cerca del 64 % contra empresas con menos de $25M de facturación.", "https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text"),
            ("La Ley Europea de Accesibilidad aplica desde el 28 de junio de 2025 al comercio electrónico B2C; solo se eximen las microempresas que prestan servicios (menos de 10 empleados y €2M).", "https://eur-lex.europa.eu/eli/dir/2019/882/oj"),
            ("La FTC multó a accesiBe con $1M en 2025 por decir que su overlay hacía cumplir WCAG. Los overlays no son la solución.", "https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million")],
        "how": "Cómo funciona el auditor", "steps": [
            ("Recorre páginas y estados", "Playwright abre cada página y luego el menú, el diálogo y el formulario con errores, porque muchas barreras solo existen en esos estados."),
            ("axe-core + 11 comprobaciones propias", "axe-core cubre la parte basada en reglas; las comprobaciones propias cubren foco visible, foco en diálogos, movimiento, subtítulos, idioma de fragmentos, arrastre y pruebas cognitivas."),
            ("Evidencia y arreglos", "Cada hallazgo trae captura, el HTML que falla, el criterio WCAG y el arreglo en código, en inglés y en español."),
            ("Revisión manual y monitoreo", "Lista manual de 12 puntos (teclado, NVDA/VoiceOver, zoom, reflow) y re-auditoría semanal que avisa de regresiones.")],
        "table": "Las 40 barreras sembradas", "c_id": "ID", "c_wcag": "WCAG", "c_desc": "Barrera", "c_page": "Página", "c_det": "Detectada",
        "yes": "sí", "no": "no",
        "limits": "Límites, con honestidad", "limits_txt": "Yo sembré estas barreras y construí el detector, así que el 100 % aquí es el mejor caso. En sitios reales las herramientas automáticas solo encuentran una parte de los problemas; por eso cada auditoría incluye la revisión manual y la prueba con lector de pantalla.",
        "cta_h": "¿Lo quieres para tu tienda?", "cta_t": "Audito, corrijo y monitoreo WCAG 2.2 AA en tiendas en línea, en inglés y en español.", "cta": "Agenda una llamada de 15 minutos",
        "foot": "Casa Tamarindo es una tienda ficticia. No se usaron datos de clientes reales.",
    },
}


def page(lang, res, det):
    t = T[lang]
    rel = "../" if lang == "es" else ""
    url = BASE_URL + ("/es/" if lang == "es" else "/")
    alt = BASE_URL + ("/" if lang == "es" else "/es/")
    found, after = res["seeded_detected"], res["after"]["instances"]
    kb = res["keyboard_purchase_after"]["passed"]
    why = "".join(f'<li>{escape(txt)} <a href="{src}">Source</a></li>' if lang == "en" else f'<li>{escape(txt)} <a href="{src}">Fuente</a></li>' for txt, src in t["why_items"])
    steps = "".join(f"<li><h3>{escape(a)}</h3><p>{escape(b)}</p></li>" for a, b in t["steps"])
    rows = "".join(
        f'<tr><td class="mono">{d["id"]}</td><td class="mono">{d["wcag"]}</td><td>{escape(d["description"] if lang == "en" else ES_DESC[d["id"]])}</td>'
        f'<td>{d["page"]}</td><td><span class="pill {"good" if d["detected"] else "bad"}">{t["yes"] if d["detected"] else t["no"]}</span></td></tr>' for d in det)
    rep = lambda v: (f'<a class="btn ghost" href="{rel}informe/{v}/en.html" lang="en">{t["report_en"]}</a>'
                     f'<a class="btn ghost" href="{rel}informe/{v}/es.html" lang="es">{t["report_es"]}</a>'
                     f'<a class="btn ghost" href="{rel}informe/{v}/{"audit-en" if lang == "en" else "auditoria-es"}.pdf">{t["pdf"]}</a>')
    ld = json.dumps({"@context": "https://schema.org", "@type": "TechArticle", "headline": t["title"], "description": t["desc"], "inLanguage": lang,
                     "author": {"@type": "Person", "name": "Jeremy López"}, "url": url}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t['title'])}</title><meta name="description" content="{escape(t['desc'])}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="{'en' if lang == 'es' else 'es'}" href="{alt}"><link rel="alternate" hreflang="{lang}" href="{url}">
<meta property="og:title" content="{escape(t['title'])}"><meta property="og:description" content="{escape(t['desc'])}"><meta property="og:type" content="article"><meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="{rel}fonts/Syne-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}case.css"><script src="{rel}site.js" defer></script>
<script type="application/ld+json">{ld}</script></head>
<body><a class="skip" href="#main">{t['skip']}</a>
<div class="wrap"><header class="top"><a class="brand" href="{rel or './'}">WCAG Auditor</a><nav aria-label="Site"><a class="chip" href="{'/' if lang == 'es' else '/es/'}" lang="{'en' if lang == 'es' else 'es'}">{t['other']}</a><button class="theme-btn" id="theme" type="button">{t['theme']}</button></nav></header></div>
<main id="main" class="wrap">
<div class="hero"><p class="kicker">{t['kicker']}</p><h1>{t['h1'].format(found=found, after=after)}</h1><p class="lede">{escape(t['lede'])}</p></div>
<div class="score" role="group" aria-label="Results"><div><div class="n">{found}/40</div><div class="l">{t['s1']}</div></div><div><div class="n">{res['detection_rate']:.0%}</div><div class="l">{t['s2']}</div></div>
<div class="hl"><div class="n">{after}</div><div class="l">{t['s3']}</div></div><div><div class="n">{'✓' if kb else '✗'}</div><div class="l">{t['s4']}: {t['pass'] if kb else t['fail']}</div></div></div>
<section aria-labelledby="ba" class="first"><h2 id="ba" class="visually-hidden">{t['before']} / {t['after']}</h2><div class="split">
<div class="panel before"><p class="tag">{t['before']}</p><h3>{t['before_t']}</h3><p>{t['before_d'].format(bi=res['before']['instances'], br=res['before']['rules'])}</p><div class="actions"><a class="btn" href="{rel}antes/">{t['open_store']}</a>{rep('antes')}</div></div>
<div class="panel after"><p class="tag">{t['after']}</p><h3>{t['after_t']}</h3><p>{t['after_d'].format(ai=after)}</p><div class="actions"><a class="btn" href="{rel}despues/">{t['open_store']}</a>{rep('despues')}</div></div>
</div></section>
<section aria-labelledby="why"><h2 id="why">{t['why']}</h2><ul>{why}</ul></section>
<section aria-labelledby="how"><h2 id="how">{t['how']}</h2><ol class="steps">{steps}</ol></section>
<section aria-labelledby="tbl"><h2 id="tbl">{t['table']}</h2><div class="table-wrap" tabindex="0" role="region" aria-label="{t['table']} · {'tabla desplazable' if lang == 'es' else 'scrollable table'}"><table><thead><tr><th scope="col">{t['c_id']}</th><th scope="col">{t['c_wcag']}</th><th scope="col">{t['c_desc']}</th><th scope="col">{t['c_page']}</th><th scope="col">{t['c_det']}</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section aria-labelledby="lim"><h2 id="lim">{t['limits']}</h2><p>{escape(t['limits_txt'])}</p><p class="disclaimer">{DISCLAIMER_EN}{'<br><span lang="es">' + DISCLAIMER_ES + '</span>' if lang == 'es' else ''}</p></section>
<section aria-labelledby="cta"><h2 id="cta">{t['cta_h']}</h2><p>{t['cta_t']}</p><p><a class="btn" href="{CAL}">{t['cta']}</a></p></section>
</main><footer class="wrap"><p>{t['foot']}</p><p>Jeremy López · Jeiperd Solutions</p></footer></body></html>"""


FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#121212"/><path d="M8 17l5 5 11-12" fill="none" stroke="#c6f432" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def main(skip_reports=False):
    res = json.loads((VER / "resultados.json").read_text(encoding="utf-8"))
    det = json.loads((VER / "deteccion.json").read_text(encoding="utf-8"))
    for name in ("case.css", "site.js"):
        shutil.copy(ROOT / "assets" / name, SITE / name)
    fonts = SITE / "fonts"
    if fonts.exists():
        shutil.rmtree(fonts)
    shutil.copytree(ROOT / "assets" / "fonts", fonts)
    (SITE / "es").mkdir(exist_ok=True)
    (SITE / "index.html").write_text(page("en", res, det), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es", res, det), encoding="utf-8")
    (SITE / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /antes/\nDisallow: /despues/\n\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      f"  <url><loc>{BASE_URL}/</loc></url>\n  <url><loc>{BASE_URL}/es/</loc></url>\n</urlset>\n", encoding="utf-8")
    shutil.copy(ROOT / "vercel.json", SITE / "vercel.json")
    if not skip_reports:
        for v, name in (("antes", "Casa Tamarindo (demo) · Before"), ("despues", "Casa Tamarindo (demo) · After")):
            audit = json.loads((VER / f"auditoria-{v}.json").read_text(encoding="utf-8"))
            write_reports(audit, SITE / "informe" / v, name, rel="../../")
    print("ok: caso de estudio e informes en", SITE)


if __name__ == "__main__":
    main(skip_reports="--sin-informes" in sys.argv)
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
