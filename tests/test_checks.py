"""Comprobaciones propias contra HTML mínimo (bueno y malo), en Chromium real."""
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

from auditor.rules import CUSTOM, meta, wcag_from_tags
from store.seeded import SEEDED

JS = (Path(__file__).resolve().parent.parent / "auditor" / "checks.js").read_text(encoding="utf-8")

CASES = {
    "tableHeaders": ('<table><tr><td>Size</td><td>cm</td></tr><tr><td>S</td><td>48</td></tr></table>',
                     '<table><tr><th scope="col">Size</th><th scope="col">cm</th></tr><tr><td>S</td><td>48</td></tr></table>'),
    "videoCaptions": ('<video src="x.mp4"></video>', '<video src="x.mp4"><track kind="captions" src="x.vtt" srclang="en"></video>'),
    "langParts": ('<main><p>Every piece is made by hand and shipped to your door from our workshop in the hills.</p><p>Todas nuestras piezas se hacen a mano en talleres familiares de Moca con barro local.</p></main>',
                  '<main><p>Every piece is made by hand and shipped to your door from our workshop in the hills.</p><p lang="es">Todas nuestras piezas se hacen a mano en talleres familiares de Moca con barro local.</p></main>'),
    "radioGroup": ('<div><div><input type="radio" name="s" id="a"><label for="a">A</label></div><div><input type="radio" name="s" id="b"><label for="b">B</label></div></div>',
                   '<fieldset><legend>Ship</legend><input type="radio" name="s" id="a"><label for="a">A</label><input type="radio" name="s" id="b"><label for="b">B</label></fieldset>'),
    "keyboard": ('<div style="cursor:pointer">Add</div>', '<button type="button">Add</button>'),
    "dragAlternative": ('<div><div style="cursor:grab;width:40px;height:40px">o</div></div>',
                        '<div><button aria-label="less">-</button><input type="number"><button aria-label="more">+</button></div>'),
    "cognitiveAuth": ('<form><p>Drag the piece into the hole to prove you are human</p></form>', '<form><p>We check for spam on our side.</p></form>'),
}


class CustomChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()
        cls.page = cls.browser.new_page()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def run_check(self, fn, html):
        self.page.set_content(f'<!doctype html><html lang="en"><body>{html}</body></html>')
        self.page.add_script_tag(content=JS)
        return self.page.evaluate(f"() => window.__jp.{fn}()")

    def test_malo_detectado_y_bueno_limpio(self):
        for fn, (bad, good) in CASES.items():
            with self.subTest(check=fn):
                self.assertTrue(self.run_check(fn, bad), f"{fn} no detectó el caso malo")
                self.assertEqual(self.run_check(fn, good), [], f"{fn} dio falso positivo")

    def test_errores_asociados(self):
        bad = '<form><input id="e"><p class="err">Enter an email</p></form>'
        good = '<form><input id="e" aria-describedby="e-err" aria-invalid="true"><p class="err" id="e-err">Enter an email</p></form>'
        self.assertTrue(self.run_check("formErrors", bad))
        self.assertEqual(self.run_check("formErrors", good), [])


class Metadata(unittest.TestCase):
    def test_sembrados(self):
        self.assertEqual(len(SEEDED), 40)
        self.assertEqual(len({s[0] for s in SEEDED}), 40)
        for sid, _page, _wcag, rule, _desc in SEEDED:
            if rule.startswith("jp-"):
                self.assertIn(rule, CUSTOM, sid)

    def test_wcag_desde_tags(self):
        self.assertEqual(wcag_from_tags("color-contrast", ["cat.color", "wcag2aa", "wcag143"]), ["1.4.3"])
        self.assertEqual(wcag_from_tags("region", ["best-practice"]), ["1.3.1 (best practice)"])

    def test_meta_bilingue(self):
        for rule in list(CUSTOM) + ["image-alt", "label"]:
            for lang in ("en", "es"):
                m = meta(rule, lang, "help")
                self.assertTrue(m["title"] and m["fix"], (rule, lang))


if __name__ == "__main__":
    unittest.main()
