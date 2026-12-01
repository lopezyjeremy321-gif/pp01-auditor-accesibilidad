"""Ilustraciones SVG propias de los productos demo (sin fotos de terceros)."""

PAL = {"barro": "#8a4b2a", "barro2": "#b8683d", "mango": "#f2a541", "hoja": "#2f5d3a", "crema": "#fbf5ea",
       "paja": "#d9b36a", "paja2": "#b58f45", "larimar": "#5fb7cf", "larimar2": "#2f7f99", "cacao": "#4a2a17", "cacao2": "#6b3d22"}


def _svg(body, bg=None):
    rect = f'<rect width="200" height="200" rx="24" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{rect}{body}</svg>'


def vase(c1=PAL["barro"], c2=PAL["mango"], c3=PAL["hoja"]):
    return _svg(f'<path d="M78 30h44v14c0 10 26 22 26 62 0 40-22 66-48 66s-48-26-48-66c0-40 26-52 26-62z" fill="{c1}"/>'
                f'<rect x="74" y="24" width="52" height="12" rx="6" fill="{c1}"/>'
                f'<path d="M56 104h88" stroke="{c2}" stroke-width="10"/><path d="M60 126h80" stroke="{c3}" stroke-width="6"/>'
                f'<path d="M66 146c12 8 56 8 68 0" stroke="{c2}" stroke-width="4" fill="none"/>')


def hat():
    return _svg(f'<ellipse cx="100" cy="128" rx="84" ry="26" fill="{PAL["paja"]}"/>'
                f'<path d="M58 124c0-46 18-68 42-68s42 22 42 68z" fill="{PAL["paja2"]}"/>'
                f'<path d="M58 112h84" stroke="{PAL["hoja"]}" stroke-width="10"/>')


def hammock():
    return _svg(f'<path d="M24 40v130M176 40v130" stroke="{PAL["cacao2"]}" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M24 70c40 70 112 70 152 0" fill="{PAL["mango"]}"/>'
                f'<path d="M24 70c40 50 112 50 152 0" fill="none" stroke="{PAL["hoja"]}" stroke-width="6"/>'
                f'<path d="M60 96v26M100 104v30M140 96v26" stroke="{PAL["crema"]}" stroke-width="4"/>')


def mug():
    return _svg(f'<rect x="48" y="70" width="90" height="96" rx="14" fill="{PAL["hoja"]}"/>'
                f'<path d="M138 92c30 0 30 46 0 46" fill="none" stroke="{PAL["hoja"]}" stroke-width="12"/>'
                f'<path d="M72 54c-8-12 8-18 0-30M98 54c-8-12 8-18 0-30M124 54c-8-12 8-18 0-30" stroke="{PAL["barro2"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                f'<rect x="60" y="106" width="66" height="10" rx="5" fill="{PAL["mango"]}"/>')


def pendant():
    return _svg(f'<path d="M40 30c20 60 100 60 120 0" fill="none" stroke="{PAL["paja2"]}" stroke-width="4"/>'
                f'<path d="M100 84c26 30 34 50 34 64a34 34 0 0 1-68 0c0-14 8-34 34-64z" fill="{PAL["larimar"]}"/>'
                f'<path d="M86 140c8 10 22 12 32 4" stroke="{PAL["larimar2"]}" stroke-width="5" fill="none"/>')


def cacao():
    squares = "".join(f'<rect x="{46 + 38 * (i % 3)}" y="{40 + 40 * (i // 3)}" width="32" height="34" rx="5" fill="{PAL["cacao2"]}"/>' for i in range(9))
    return _svg(f'<rect x="38" y="32" width="124" height="136" rx="12" fill="{PAL["cacao"]}"/>{squares}')


def logo():
    return _svg(f'<path d="M30 120c10-60 60-90 120-80-6 50-50 96-110 92z" fill="{PAL["barro"]}"/>'
                f'<circle cx="70" cy="104" r="11" fill="{PAL["mango"]}"/><circle cx="98" cy="86" r="11" fill="{PAL["mango"]}"/><circle cx="124" cy="66" r="10" fill="{PAL["mango"]}"/>')


IMAGES = {
    "logo.svg": logo(),
    "jarron.svg": vase(),
    "jarron-2.svg": vase(PAL["barro2"], PAL["hoja"], PAL["mango"]),
    "jarron-3.svg": vase(PAL["cacao2"], PAL["paja"], PAL["larimar"]),
    "sombrero.svg": hat(),
    "hamaca.svg": hammock(),
    "taza.svg": mug(),
    "larimar.svg": pendant(),
    "cacao.svg": cacao(),
}

PRODUCTS = [
    ("jarron", "Moca clay vase", "Jarrón de barro de Moca", 48, "jarron.svg", "Pottery"),
    ("sombrero", "Cana palm hat", "Sombrero de cana", 36, "sombrero.svg", "Textiles"),
    ("hamaca", "Cotton hammock", "Hamaca de algodón", 89, "hamaca.svg", "Textiles"),
    ("taza", "Barahona coffee mug", "Taza de café de Barahona", 18, "taza.svg", "Pottery"),
    ("larimar", "Larimar pendant", "Colgante de larimar", 64, "larimar.svg", "Jewelry"),
    ("cacao", "Cacao bar 70%", "Barra de cacao 70 %", 9, "cacao.svg", "Food"),
]
