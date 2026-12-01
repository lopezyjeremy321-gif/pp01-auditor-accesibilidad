"""Contraste WCAG de los tokens (claro y oscuro) y regla de no-hex fuera de la capa 1, para la tienda y el caso."""
import re
import unittest
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def load(name):
    css = (ASSETS / name).read_text(encoding="utf-8")
    end = css.index("Capa 2")
    prims = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", css[:end]))
    light = dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", re.search(r"Capa 2[^\n]*\n:root\s*\{([^}]*)\}", css).group(1)))
    dark = dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", re.search(r':root\[data-theme="dark"\]\s*\{([^}]*)\}', css).group(1)))
    pref = dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", re.search(r':root:not\(\[data-theme="light"\]\)\s*\{([^}]*)\}', css).group(1)))
    return css, end, prims, light, dark, pref


def lum(h):
    rgb = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


PAIRS = {
    "store.css": ([("fg", "bg"), ("fg", "surface"), ("fg", "surface-2"), ("fg-muted", "bg"), ("fg-muted", "surface"), ("fg-muted", "surface-2"),
                   ("brand", "bg"), ("brand", "surface"), ("accent-fg", "accent-bg"), ("ok", "surface"), ("ok", "ok-bg"), ("error", "bg"),
                   ("error", "error-bg"), ("fg", "accent-soft"), ("fg", "error-bg")],
                  [("border-strong", "surface"), ("focus", "bg"), ("focus", "surface")]),
    "case.css": ([("fg", "bg"), ("fg", "surface"), ("fg", "surface-2"), ("fg-muted", "bg"), ("fg-muted", "surface"), ("fg-muted", "surface-2"),
                  ("accent", "bg"), ("accent", "accent-bg"), ("mark-fg", "mark-bg"), ("bad", "bad-bg"), ("warn", "warn-bg"),
                  ("good", "good-bg"), ("action-fg", "action-bg"), ("bad", "surface"), ("good", "surface")],
                 [("border-strong", "surface"), ("focus", "bg")]),
}


class TokenTests(unittest.TestCase):
    def test_contraste(self):
        for name, (text, ui) in PAIRS.items():
            _css, _end, prims, light, dark, _pref = load(name)
            for theme, tname in ((light, "claro"), (dark, "oscuro")):
                for fg, bg in text:
                    r = ratio(prims[theme[fg]], prims[theme[bg]])
                    self.assertGreaterEqual(r, 4.5, f"{name} {tname}: {fg}/{bg} = {r:.2f}")
                for fg, bg in ui:
                    r = ratio(prims[theme[fg]], prims[theme[bg]])
                    self.assertGreaterEqual(r, 3.0, f"{name} {tname}: {fg}/{bg} = {r:.2f}")

    def test_oscuro_preferido_igual_al_forzado(self):
        for name in PAIRS:
            *_rest, dark, pref = load(name)
            self.assertEqual(dark, pref, name)

    def test_sin_hex_fuera_de_capa_1(self):
        for name in PAIRS:
            css, end, *_ = load(name)
            self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", css[end:]), [], name)


if __name__ == "__main__":
    unittest.main()
