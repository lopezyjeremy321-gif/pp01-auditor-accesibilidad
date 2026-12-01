"""Modo prospección: UNA visita a la página de inicio de cada URL, como un visitante normal.
Respeta robots.txt, no rastrea, no envía formularios. Genera un PDF de 2 páginas EN o ES.
Es una revisión automática parcial de una sola página, no una auditoría."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import httpx
from axe_playwright_python.sync_playwright import Axe
from jinja2 import Environment, select_autoescape
from playwright.sync_api import sync_playwright

from .rules import SEVERITY_ORDER, meta, wcag_from_tags

UA = "Mozilla/5.0 (compatible; JeiperdAccessCheck/0.1; one homepage visit)"
OVERLAYS = {"accessiBe": ["acsbapp.com", "accessibe.com"], "UserWay": ["userway.org"], "AudioEye": ["audioeye.com"],
            "EqualWeb": ["equalweb.com", "nagich.co"], "Max Access": ["maxaccess.io"], "Recite Me": ["reciteme.com"],
            "Essential Accessibility": ["essentialaccessibility.com"], "Accessibility Adapter": ["accessibilityadapter.com"]}
WCAG_ONLY = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]

TXT = {
    "en": {"h": "Quick accessibility check", "sub": "Automated, partial check of ONE page (the homepage) on {date}. It is not an audit.",
           "found": "{n} barrier types found automatically on this page", "overlay": "Overlay detected: {o}. Overlays do not make a site conform to WCAG; in 2025 the FTC fined accessiBe $1M over that claim.",
           "why": "Why it matters", "why_t": "In the US, ADA lawsuits over websites run in the thousands each year and do not exempt small businesses. In the EU, the Accessibility Act applies to B2C online stores since June 2025.",
           "next": "What a full audit adds", "next_t": "Every template and state (menus, cart, checkout, forms), keyboard and screen-reader testing, a prioritized fix list with code, and a re-test after fixes.",
           "cta": "Reply to this email or book 15 minutes: {cal}", "fix": "How to fix", "crit": "WCAG", "disc": "This is an automated check of a single page and does not cover everything WCAG requires. It is not legal advice or a certification."},
    "es": {"h": "Revisión rápida de accesibilidad", "sub": "Revisión automática y parcial de UNA página (la de inicio) el {date}. No es una auditoría.",
           "found": "{n} tipos de barrera encontrados automáticamente en esta página", "overlay": "Se detectó un overlay: {o}. Los overlays no hacen que un sitio cumpla WCAG; en 2025 la FTC multó a accesiBe con $1M por afirmarlo.",
           "why": "Por qué importa", "why_t": "En EE. UU. hay miles de demandas ADA por sitios web cada año y no eximen a los negocios pequeños. En la UE, la Ley de Accesibilidad aplica a las tiendas en línea B2C desde junio de 2025.",
           "next": "Qué agrega una auditoría completa", "next_t": "Todas las plantillas y estados (menús, carrito, pago, formularios), pruebas con teclado y lector de pantalla, lista priorizada de arreglos con código y re-prueba al terminar.",
           "cta": "Responde este correo o agenda 15 minutos: {cal}", "fix": "Cómo se arregla", "crit": "WCAG", "disc": "Esta es una revisión automática de una sola página y no cubre todo lo que exige WCAG. No es asesoría legal ni una certificación."},
}

TEMPLATE = """<!doctype html><html lang="{{ lang }}"><head><meta charset="utf-8"><title>{{ t.h }} · {{ name }}</title>
<link rel="stylesheet" href="{{ css }}"></head><body><main class="wrap">
<div class="hero"><p class="kicker">{{ t.h }}</p><h1>{{ name }}</h1><p class="lede">{{ t.sub.format(date=date) }}</p><p class="mono">{{ url }}</p></div>
<div class="score"><div class="hl"><div class="n">{{ groups|length }}</div><div class="l">{{ t.found.format(n=groups|length) }}</div></div></div>
{% if overlay %}<p class="disclaimer">{{ t.overlay.format(o=overlay) }}</p>{% endif %}
{% for g in groups[:5] %}<article class="finding {{ g.impact }}"><h3>{{ g.title }}</h3><p class="meta"><span class="mono">{{ t.crit }} {{ g.wcag }}</span><span>× {{ g.count }}</span></p>
{% if g.shot %}<img class="shot" src="{{ g.shot }}" alt="">{% endif %}<p><strong>{{ t.fix }}:</strong> {{ g.fix }}</p></article>{% endfor %}
<section><h2>{{ t.why }}</h2><p>{{ t.why_t }}</p><h2>{{ t.next }}</h2><p>{{ t.next_t }}</p><p><strong>{{ t.cta.format(cal=cal) }}</strong></p>
<p class="disclaimer">{{ t.disc }}</p><p>Jeremy López · Jeiperd Solutions</p></section></main></body></html>"""


def robots_allows(url: str) -> bool:
    p = urlparse(url)
    try:
        r = httpx.get(f"{p.scheme}://{p.netloc}/robots.txt", headers={"User-Agent": UA}, timeout=10, follow_redirects=True)
    except httpx.HTTPError:
        return False
    if r.status_code >= 400:
        return r.status_code in (404, 410)
    rp = RobotFileParser()
    rp.parse(r.text.splitlines())
    return rp.can_fetch(UA, url) and rp.can_fetch("*", url)


def prospect(urls: list[str], lang: str, out_dir: Path, css_path: Path, cal: str, date: str) -> list[dict]:
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    env = Environment(autoescape=select_autoescape(default=True))
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 900})
        for url in urls:
            slug = re.sub(r"[^a-z0-9]+", "-", urlparse(url).netloc.lower()).strip("-")
            if not robots_allows(url):
                results.append({"url": url, "status": "skipped: robots.txt"})
                continue
            page = ctx.new_page()
            try:
                page.goto(url, wait_until="load", timeout=30000)
                page.wait_for_timeout(1500)
                scripts = " ".join(page.eval_on_selector_all("script[src]", "els => els.map(e => e.src)")).lower()
                overlay = next((n for n, keys in OVERLAYS.items() if any(k in scripts for k in keys)), None)
                name = page.evaluate("() => (document.querySelector('meta[property=\"og:site_name\"]') || {}).content || document.title || location.hostname")
                viol = Axe().run(page, options={"runOnly": {"type": "tag", "values": WCAG_ONLY}, "resultTypes": ["violations"]}).response["violations"]
                viol.sort(key=lambda v: (SEVERITY_ORDER.get(v.get("impact"), 9), -len(v["nodes"])))
                groups = []
                for k, v in enumerate(viol[:5]):
                    shot = out_dir / f"{slug}-{k}.png"
                    try:
                        page.locator(v["nodes"][0]["target"][0]).first.screenshot(path=str(shot), timeout=2500)
                        shot_rel = shot.name
                    except Exception:
                        shot_rel = None
                    m = meta(v["id"], lang, v.get("help", ""))
                    groups.append({"impact": v.get("impact") or "moderate", "wcag": ", ".join(wcag_from_tags(v["id"], v.get("tags", []))),
                                   "count": len(v["nodes"]), "shot": shot_rel, **m})
                html = env.from_string(TEMPLATE).render(t=TXT[lang], lang=lang, name=name[:80], url=url, date=date, groups=groups, overlay=overlay, cal=cal, css=css_path.as_uri())
                hp = out_dir / f"{slug}-{lang}.html"
                hp.write_text(html, encoding="utf-8")
                pdf_page = ctx.new_page()
                pdf_page.goto(hp.as_uri(), wait_until="load")
                pdf_page.emulate_media(media="print", color_scheme="light")
                pdf = out_dir / f"{slug}-{lang}.pdf"
                pdf_page.pdf(path=str(pdf), format="Letter", print_background=True, page_ranges="1-2",
                             margin={"top": "12mm", "bottom": "12mm", "left": "12mm", "right": "12mm"})
                pdf_page.close()
                results.append({"url": url, "status": "ok", "name": name, "overlay": overlay, "issues": len(viol), "pdf": str(pdf)})
            except Exception as exc:
                results.append({"url": url, "status": f"error: {type(exc).__name__}"})
            finally:
                page.close()
        b.close()
    return results
