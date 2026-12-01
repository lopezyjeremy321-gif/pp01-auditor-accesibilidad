"""Motor de auditoría: Playwright + axe-core + comprobaciones propias, por página y por estado.
Solo se usa contra la tienda demo, sitios propios o sitios con autorización escrita."""
from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

from .rules import AXE_TAGS, CUSTOM, wcag_from_tags

CHECKS_JS = (Path(__file__).parent / "checks.js").read_text(encoding="utf-8")
STATIC_CHECKS = {
    "jp-table-headers": "tableHeaders", "jp-video-captions": "videoCaptions", "jp-lang-parts": "langParts",
    "jp-radio-group": "radioGroup", "jp-keyboard": "keyboard", "jp-drag-alternative": "dragAlternative",
    "jp-cognitive-auth": "cognitiveAuth",
}


class PageAudit:
    def __init__(self, page, name: str, shots: Path | None):
        self.page, self.name, self.shots = page, name, shots
        self.findings: dict[str, dict] = {}

    # --- registro ---
    def _finding(self, rule, source, impact, wcag, help_text, help_url=""):
        f = self.findings.get(rule)
        if not f:
            f = self.findings[rule] = {"rule": rule, "source": source, "impact": impact, "wcag": wcag,
                                       "help": help_text, "help_url": help_url, "nodes": [], "screenshot": None}
        return f

    def _add_nodes(self, f, nodes, state):
        seen = {n["target"] for n in f["nodes"]}
        new = [dict(n, state=state) for n in nodes if n["target"] not in seen]
        f["nodes"].extend(new)
        if new and f["screenshot"] is None and self.shots is not None:
            f["screenshot"] = self._shot(f["rule"], new[0]["target"])

    def _shot(self, rule, target):
        rel = f"img/{self.name}-{rule}.png"
        path = self.shots / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            if target in ("html", "body", "head") or target.startswith("head"):
                self.page.screenshot(path=str(path))
            else:
                loc = self.page.locator(target).first
                loc.scroll_into_view_if_needed(timeout=1500)
                loc.screenshot(path=str(path), timeout=2500)
            return rel
        except Exception:
            try:
                self.page.screenshot(path=str(path))
                return rel
            except Exception:
                return None

    # --- axe ---
    def run_axe(self, state):
        res = Axe().run(self.page, options={"runOnly": {"type": "tag", "values": AXE_TAGS}, "resultTypes": ["violations"]})
        for v in res.response.get("violations", []):
            f = self._finding(v["id"], "axe", v.get("impact") or "moderate", wcag_from_tags(v["id"], v.get("tags", [])), v.get("help", ""), v.get("helpUrl", ""))
            nodes = []
            for n in v.get("nodes", []):
                tgt = n.get("target") or ["html"]
                top = tgt[0] if isinstance(tgt[0], str) else str(tgt[0])
                seeds = self.page.evaluate("s => window.__jp ? window.__jp.seedsOfTarget(s) : []", top)
                nodes.append({"target": " >>> ".join(map(str, tgt)) if len(tgt) > 1 else top, "html": (n.get("html") or "")[:300], "seeds": seeds})
            self._add_nodes(f, nodes, state)

    # --- comprobaciones propias ---
    def custom(self, rule, nodes, state):
        if not nodes:
            return
        wcag, impact, en, *_ = CUSTOM[rule]
        f = self._finding(rule, "custom", impact, [wcag], en)
        self._add_nodes(f, nodes, state)

    def run_static_checks(self, state):
        for rule, fn in STATIC_CHECKS.items():
            self.custom(rule, self.page.evaluate(f"() => window.__jp.{fn}()"), state)

    def check_focus_visible(self, max_tabs=25):
        looks = self.page.evaluate("() => window.__jp.looksAll()")
        self.page.evaluate("() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); }")
        bad, seen = [], set()
        for _ in range(max_tabs):
            self.page.keyboard.press("Tab")
            st = self.page.evaluate("() => window.__jp.focusState()")
            if not st or st["node"]["target"] in seen:
                continue
            seen.add(st["node"]["target"])
            if not st["outline"] and not st["shadow"] and looks.get(st["node"]["target"]) == st["look"]:
                bad.append(st["node"])
        self.custom("jp-focus-visible", bad[:6], "keyboard")

    def check_carousels(self, wait_s=6.0):
        cands = self.page.evaluate("() => window.__jp.carouselCandidates()")
        if not cands:
            return
        before = {c: self.page.evaluate("s => window.__jp.carouselSignature(s)", c) for c in cands}
        time.sleep(wait_s)
        bad = []
        for c in cands:
            after = self.page.evaluate("s => window.__jp.carouselSignature(s)", c)
            if after != before[c] and not self.page.evaluate("s => window.__jp.carouselHasPause(s)", c):
                bad.append(self.page.evaluate("s => window.__jp.carouselNode(s)", c))
        self.custom("jp-carousel-pause", [b for b in bad if b], "timing")

    def check_modal_focus(self, state):
        layer = self.page.evaluate("() => window.__jp.openLayer()")
        if not layer:
            return
        inside_at_open = self.page.evaluate("s => window.__jp.focusInside(s)", layer)
        escaped = False
        for _ in range(12):
            self.page.keyboard.press("Tab")
            if self.page.evaluate("s => window.__jp.focusEscaped(s)", layer):
                escaped = True
                break
        if not inside_at_open or escaped:
            self.custom("jp-modal-focus", [self.page.evaluate("s => window.__jp.nodeOf(document.querySelector(s))", layer)], state)


def _goto(page, url):
    page.goto(url, wait_until="networkidle", timeout=30000)
    page.wait_for_timeout(300)


def audit_site(base_url: str, pages_cfg: list[dict], shots_dir: Path | None = None, carousel_wait=6.0) -> dict:
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    out_pages = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="no-preference")
        ctx.add_init_script(CHECKS_JS)
        for pc in pages_cfg:
            url = urljoin(base_url, pc["path"])
            page = ctx.new_page()
            pa = PageAudit(page, pc["name"], shots_dir)
            _goto(page, url)
            pa.run_axe("base")
            pa.run_static_checks("base")
            pa.check_carousels(carousel_wait)
            _goto(page, url)
            pa.check_focus_visible()
            for st in pc.get("states", []):
                _goto(page, url)
                if "click" in st:
                    loc = page.locator(st["click"]).first
                    loc.click(timeout=3000)
                elif "submit" in st:
                    page.evaluate("s => document.querySelector(s).requestSubmit()", st["submit"])
                page.wait_for_timeout(500)
                pa.run_axe(st["name"])
                if st.get("modal"):
                    pa.check_modal_focus(st["name"])
                if "submit" in st:
                    pa.custom("jp-form-errors", page.evaluate("() => window.__jp.formErrors()"), st["name"])
                    pa.run_static_checks(st["name"])
            out_pages.append({"name": pc["name"], "url": url, "findings": list(pa.findings.values())})
            page.close()
        browser.close()
    return {"base_url": base_url, "started": started, "engine": "axe-core 4.14 + jp checks", "pages": out_pages}


def flatten(result: dict) -> list[tuple[str, str, str]]:
    """(página, regla, target) de cada nodo, para comparar auditorías."""
    return sorted({(p["name"], f["rule"], n["target"]) for p in result["pages"] for f in p["findings"] for n in f["nodes"]})
