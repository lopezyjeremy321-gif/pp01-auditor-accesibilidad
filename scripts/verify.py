"""Verificación medida de P1. Sirve site/ en local, audita antes y después, mide detección,
prueba la compra solo con teclado y guarda verificacion/*.json.
Uso: python scripts/verify.py [--fast]"""
import functools
import json
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from playwright.sync_api import sync_playwright  # noqa: E402

from auditor.engine import audit_site  # noqa: E402
from store.seeded import SEEDED  # noqa: E402

SITE = ROOT / "site"
VER = ROOT / "verificacion"
PORT = 4310


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def detection(result):
    by_page = {p["name"]: p["findings"] for p in result["pages"]}
    rows = []
    for sid, page, wcag, rule, desc in SEEDED:
        hit = any(f["rule"] == rule and any(sid in n["seeds"] for n in f["nodes"]) for f in by_page.get(page, []))
        rows.append({"id": sid, "page": page, "wcag": wcag, "rule": rule, "description": desc, "detected": hit})
    return rows


def tab_to(page, js_pred, limit=80):
    for _ in range(limit):
        page.keyboard.press("Tab")
        if page.evaluate(f"() => {{ const el = document.activeElement; return !!el && ({js_pred}); }}"):
            return True
    return False


def keyboard_purchase(base):
    steps = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page()
        page.goto(base + "producto.html", wait_until="networkidle")
        steps["focus_add"] = tab_to(page, "el.textContent.trim() === 'Add to cart'")
        page.keyboard.press("Enter")
        page.wait_for_timeout(200)
        steps["status_announced"] = "added to cart" in page.inner_text("#cart-status")
        steps["focus_checkout_link"] = tab_to(page, "el.textContent.trim() === 'Go to checkout'")
        page.keyboard.press("Enter")
        page.wait_for_url("**/checkout.html")
        page.wait_for_load_state("networkidle")
        for fid, val in (("name", "Ana Pérez"), ("email", "ana@example.com"), ("address", "Calle Duarte 12"), ("city", "Santo Domingo")):
            ok = tab_to(page, f"el.id === '{fid}'")
            steps[f"field_{fid}"] = ok
            page.keyboard.type(val)
        steps["focus_shipping"] = tab_to(page, "el.id === 'ship-std' || el.id === 'ship-exp'")
        page.keyboard.press("Space")
        steps["focus_submit"] = tab_to(page, "el.type === 'submit'")
        page.keyboard.press("Enter")
        page.wait_for_timeout(300)
        steps["order_confirmed"] = page.is_visible("#confirm") and page.evaluate("() => document.activeElement.id === 'confirm'")
        b.close()
    return {"passed": all(steps.values()), "steps": steps}


def main():
    fast = "--fast" in sys.argv
    cfg = json.loads((ROOT / "auditor" / "config_demo.json").read_text(encoding="utf-8"))
    srv = serve()
    base = f"http://127.0.0.1:{PORT}/"
    try:
        wait = 3.5 if fast else 6.0
        antes = audit_site(base + "antes/", cfg, SITE / "informe" / "antes", carousel_wait=wait)
        despues = audit_site(base + "despues/", cfg, SITE / "informe" / "despues", carousel_wait=wait)
        kb = keyboard_purchase(base + "despues/")
        kb_antes = keyboard_purchase(base + "antes/")
    finally:
        srv.shutdown()
    det = detection(antes)
    found = sum(r["detected"] for r in det)
    after_nodes = sum(len(f["nodes"]) for p in despues["pages"] for f in p["findings"])
    before_nodes = sum(len(f["nodes"]) for p in antes["pages"] for f in p["findings"])
    VER.mkdir(exist_ok=True)
    (VER / "auditoria-antes.json").write_text(json.dumps(antes, ensure_ascii=False, indent=1), encoding="utf-8")
    (VER / "auditoria-despues.json").write_text(json.dumps(despues, ensure_ascii=False, indent=1), encoding="utf-8")
    res = {
        "seeded_total": len(SEEDED),
        "seeded_detected": found,
        "detection_rate": round(found / len(SEEDED), 3),
        "missed": [r for r in det if not r["detected"]],
        "before": {"rules": len({f["rule"] for p in antes["pages"] for f in p["findings"]}), "instances": before_nodes},
        "after": {"rules": len({f["rule"] for p in despues["pages"] for f in p["findings"]}), "instances": after_nodes,
                  "remaining": [(p["name"], f["rule"], len(f["nodes"])) for p in despues["pages"] for f in p["findings"]]},
        "keyboard_purchase_after": kb,
        "keyboard_purchase_before": kb_antes,
        "acceptance": {"detection_ge_80": found / len(SEEDED) >= 0.8, "after_zero_findings": after_nodes == 0, "keyboard_purchase": kb["passed"]},
    }
    (VER / "deteccion.json").write_text(json.dumps(det, ensure_ascii=False, indent=1), encoding="utf-8")
    (VER / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("seeded_detected", "detection_rate", "before", "after", "acceptance")}, ensure_ascii=False, indent=1))
    print("perdidos:", [(m["id"], m["rule"]) for m in res["missed"]])
    print("teclado despues:", kb["steps"])


if __name__ == "__main__":
    main()
