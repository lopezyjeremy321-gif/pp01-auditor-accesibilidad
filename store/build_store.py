"""Genera la tienda demo "Casa Tamarindo" en dos versiones desde una sola fuente:
site/antes/   -> con las 40 barreras sembradas (store/seeded.py), cada una marcada con data-seed
site/despues/ -> la misma tienda corregida
Uso: python store/build_store.py"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from store.art import IMAGES, PRODUCTS  # noqa: E402
from store.seeded import SEEDED  # noqa: E402

SITE = ROOT / "site"
ICON_CART = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M3 4h2l2.4 11h11l2-8H6.3" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="9" cy="19.5" r="1.6" fill="currentColor"/><circle cx="17" cy="19.5" r="1.6" fill="currentColor"/></svg>'
ICON_X = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
SOCIAL = {
    "Instagram": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "Facebook": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v6h4v-6h3l1-4h-4V8z" fill="currentColor"/></svg>',
    "WhatsApp": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 20l1.3-4A8 8 0 1 1 8 19z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
}


def seed(fx, ids):
    """Atributo data-seed solo en la versión antes."""
    return "" if fx else f' data-seed="{ids}"'


def pick(fx, bad, good):
    return good if fx else bad


def head(fx, title, page_seeds="", viewport_bad=False):
    html_open = '<html lang="en">' if fx else f'<html{seed(fx, page_seeds) if page_seeds else ""}>'
    vp = "width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no" if (viewport_bad and not fx) else "width=device-width, initial-scale=1"
    title_tag = f"<title>{title} · Casa Tamarindo (demo)</title>" if title else ""
    extra_css = "" if fx else '<link rel="stylesheet" href="antes.css">'
    return (f'<!doctype html>\n{html_open}<head><meta charset="utf-8"><meta name="viewport" content="{vp}">{title_tag}'
            f'<meta name="robots" content="noindex"><link rel="icon" href="img/logo.svg" type="image/svg+xml">'
            f'<link rel="stylesheet" href="store.css">{extra_css}<script src="store.js" defer></script></head>')


def banner(fx):
    other = "../despues/" if not fx else "../antes/"
    txt = ("Demo store · AFTER: the same shop with the 40 barriers fixed." if fx
           else "Demo store · BEFORE: this version contains 40 accessibility barriers on purpose.")
    link = f'<a href="{other}">{"See the before version" if fx else "See the fixed version"}</a> · <a href="../">Case study</a>'
    if fx:
        return f'<a class="skip" href="#main">Skip to content</a><aside class="demo-bar" aria-label="Demo notice">{txt} {link}</aside>'
    return f'<div class="demo-bar">{txt} {link}</div>'


def header(fx, page):
    if fx:
        nav = ('<nav class="nav" aria-label="Main"><ul class="nav-list">'
               '<li class="has-sub"><button type="button" aria-expanded="false" aria-controls="shop-menu">Shop <span aria-hidden="true">▾</span></button>'
               '<ul class="submenu" id="shop-menu" hidden><li><a href="productos.html">All products</a></li><li><a href="productos.html#pottery">Pottery</a></li><li><a href="productos.html#textiles">Textiles</a></li></ul></li>'
               '<li><a href="producto.html">Best seller</a></li>'
               f'<li><a class="cart-link" href="checkout.html">{ICON_CART}<span>Cart (<span class="cart-count">0</span>)</span></a></li></ul></nav>')
        return (f'<header class="wrap site-head"><a class="logo" href="index.html"><img src="img/logo.svg" alt="" width="44" height="44"><span>Casa Tamarindo</span></a>{nav}</header>')
    s = page == "index"
    nav = ('<div class="nav"><div class="has-sub"><div class="pill-btn" data-menu-trigger="shop-menu">Shop ▾</div>'
           f'<ul class="submenu" id="shop-menu" role="menu" hidden{seed(fx, "F16") if s else ""}><li><a href="productos.html">All products</a></li><li><a href="productos.html#pottery">Pottery</a></li><li><a href="productos.html#textiles">Textiles</a></li></ul></div>'
           '<a class="pill-btn" href="producto.html">Best seller</a>'
           f'<button class="pill-btn cart-link" data-go="checkout.html"{seed(fx, "F03") if s else ""}>{ICON_CART}</button><span class="cart-count">0</span></div>')
    return (f'<div class="wrap site-head"><a class="logo" href="index.html"><img src="img/logo.svg" width="44" height="44"{seed(fx, "F02") if s else ""}><span>Casa Tamarindo</span></a>{nav}</div>')


def footer(fx, page):
    s = page == "index"
    if fx:
        links = "".join(f'<li><a href="#" aria-label="Casa Tamarindo on {n}">{svg}</a></li>' for n, svg in SOCIAL.items())
        return f'<footer class="wrap site-foot"><p>© 2026 Casa Tamarindo (fictional demo). Built by Jeremy López.</p><ul class="social">{links}</ul></footer>'
    links = "".join(f'<li><a href="#"{seed(fx, "F10 F17") if s else ""}>{svg}</a></li>' for n, svg in SOCIAL.items())
    return f'<div class="wrap site-foot"><p>© 2026 Casa Tamarindo (fictional demo). Built by Jeremy López.</p><ul class="social tiny">{links}</ul></div>'


def card(fx, p, page_seeds=False):
    pid, name, _es, price, img, cat = p
    s = page_seeds
    alt = pick(fx, "", f' alt="{name}"')
    if fx:
        add = f'<button type="button" class="btn" data-add data-id="{pid}" data-name="{name}" data-price="{price}">Add <span class="visually-hidden">{name}</span> to cart</button>'
        return (f'<li class="card"><div class="art"><img src="img/{img}"{alt} width="160" height="160"></div>'
                f'<h3>{name}</h3><p class="price">${price}</p><p class="hint">{cat}</p>{add}</li>')
    add = f'<div class="fake-btn" data-add data-id="{pid}" data-name="{name}" data-price="{price}"{seed(fx, "F24") if s else ""}>Add</div>'
    return (f'<div class="card"><div class="art"><img src="img/{img}" width="160" height="160"{seed(fx, "F21") if s else ""}></div>'
            f'<h5>{name}</h5><p class="price low"{seed(fx, "F22") if s else ""}>${price}</p><p class="hint">{cat}</p>{add}</div>')


def page_index(fx):
    slides = "".join(
        f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{k + 1} of 3"><img src="img/{p[4]}" alt="{p[1]}"><span class="cap">{p[1]}</span></div>' if fx
        else f'<div class="slide"><img src="img/{p[4]}"{seed(fx, "F06")}><span class="cap">{p[1]}</span></div>'
        for k, p in enumerate(PRODUCTS[:3]))
    ctrl = ('<div class="carousel-ctrl"><button type="button" id="car-prev" aria-label="Previous slide">‹</button>'
            '<button type="button" id="car-pause" aria-label="Pause slideshow">Pause</button>'
            '<button type="button" id="car-next" aria-label="Next slide">›</button></div><p class="visually-hidden" id="slide-count" aria-live="polite"></p>') if fx else ""
    carousel = (f'<section class="carousel" aria-roledescription="carousel" aria-label="Featured pieces"><div class="slides">{slides}</div>{ctrl}</section>' if fx
                else f'<div class="carousel"{seed(fx, "F05")}><div class="slides">{slides}</div></div>')
    if fx:
        modal = ('<dialog id="newsletter" aria-labelledby="nl-title"><div class="dialog-head"><h2 id="nl-title">10% off your first order</h2>'
                 f'<button type="button" class="icon-btn" id="nl-close" aria-label="Close">{ICON_X}</button></div>'
                 '<form id="nl-form"><label class="field" for="nl-email">Email</label><input type="email" id="nl-email" name="email" autocomplete="email">'
                 '<p class="hint">Demo only: nothing is sent.</p><p><button class="btn" type="submit">Subscribe</button></p><p id="nl-msg" role="status"></p></form></dialog>')
        opener = '<button type="button" class="btn accent" data-open-modal>Get 10% off</button>'
    else:
        modal = (f'<div class="modal-fake" id="newsletter" hidden{seed(fx, "F07")}><div class="box"><div class="dialog-head"><b>10% off your first order</b>'
                 f'<button class="icon-btn" id="nl-close"{seed(fx, "F08")}>{ICON_X}</button></div>'
                 f'<div>Email</div><input type="email"{seed(fx, "F09")}><p><button class="btn">Subscribe</button></p></div></div>')
        opener = f'<button class="btn accent" data-open-modal tabindex="3"{seed(fx, "F13")}>Get 10% off</button>'
    featured_h = pick(fx, f'<h4{seed(fx, "F15")}>Featured this week</h4>', '<h2>Featured this week</h2>')
    note = ('<p class="note-es" lang="es">Todas nuestras piezas se hacen a mano en talleres familiares de Moca y Higüey, con barro local y tintes naturales. Cada compra apoya directamente a las artesanas.</p>' if fx
            else f'<p class="note-es"{seed(fx, "F14")}>Todas nuestras piezas se hacen a mano en talleres familiares de Moca y Higüey, con barro local y tintes naturales. Cada compra apoya directamente a las artesanas.</p>')
    cards = "".join(card(fx, p) for p in PRODUCTS[:3])
    grid = f'<ul class="grid">{cards}</ul>' if fx else f'<div class="grid">{cards}</div>'
    spacer = "" if fx else f'<h2{seed(fx, "F18")}></h2>'
    sub = pick(fx, f'<p class="low"{seed(fx, "F04")}>Pottery, textiles and jewelry made by hand in the Dominican Republic. Shipped to the US and Spain.</p>',
               '<p>Pottery, textiles and jewelry made by hand in the Dominican Republic. Shipped to the US and Spain.</p>')
    wrap_open, wrap_close = ('<main id="main" class="wrap">', '</main>') if fx else ('<div class="wrap">', '</div>')
    sec = "section" if fx else "div"
    labelled = ' aria-labelledby="feat"' if fx else ""
    featured_h = featured_h.replace("<h2>", '<h2 id="feat">') if fx else featured_h
    return (head(fx, "Handmade in the Dominican Republic", "F01 F11 F12") + f'<body data-v="{pick(fx, "antes", "despues")}">' + banner(fx) + header(fx, "index")
            + wrap_open + f'<div class="hero"><div><h1>Handmade in the Dominican Republic</h1>{sub}<p>{opener}</p></div>{carousel}</div>'
            + spacer + f'<{sec} class="block"{labelled}>{featured_h}{grid}</{sec}>'
            + f'<{sec} class="block"{" aria-labelledby=\"story\"" if fx else ""}>{"<h2 id=\"story\">Our story</h2>" if fx else "<h4>Our story</h4>"}<p>We work with twelve family workshops. Every piece is signed by the person who made it.</p>{note}</{sec}>'
            + wrap_close + modal + footer(fx, "index") + "</body></html>")


def page_productos(fx):
    s = True
    cats = ["Pottery", "Textiles", "Jewelry", "Food"]
    if fx:
        filters = ('<fieldset><legend>Category</legend>' + "".join(f'<div class="check"><input type="checkbox" id="c-{c.lower()}"><label for="c-{c.lower()}">{c}</label></div>' for c in cats) + '</fieldset>'
                   '<label class="field" for="sort">Sort by</label><select id="sort"><option>Featured</option><option>Price: low to high</option><option>Price: high to low</option></select>')
    else:
        filters = ('<div><b>Category</b>' + "".join(f'<div class="check"><input type="checkbox"{seed(fx, "F19")}> {c}</div>' for c in cats) + '</div>'
                   f'<p><b>Sort by</b></p><select{seed(fx, "F20")}><option>Featured</option><option>Price: low to high</option><option>Price: high to low</option></select>')
    cards = "".join(card(fx, p, page_seeds=True) for p in PRODUCTS)
    grid = f'<ul class="grid">{cards}</ul>' if fx else f'<ul class="grid"{seed(fx, "F25")}>{cards}</ul>'
    rows = [("S", "48 cm", "52 cm"), ("M", "54 cm", "56 cm"), ("L", "58 cm", "60 cm")]
    if fx:
        table = ('<table><caption>Hat sizes</caption><thead><tr><th scope="col">Size</th><th scope="col">Head circumference</th><th scope="col">Brim width</th></tr></thead><tbody>'
                 + "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table>')
        hidden = '<p class="hint">Free shipping over $120. <a href="#ship">Shipping info</a></p>'
    else:
        table = (f'<table{seed(fx, "F23")}><tr><td><b>Size</b></td><td><b>Head circumference</b></td><td><b>Brim width</b></td></tr>'
                 + "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</table>')
        hidden = f'<div aria-hidden="true"{seed(fx, "F26")}><p class="hint">Free shipping over $120. <a href="#ship">Shipping info</a></p></div>'
    status = '<p id="cart-status" class="status" role="status"></p>' if fx else '<p id="cart-status" class="status"></p>'
    main_o, main_c = ('<main id="main" class="wrap">', '</main>') if fx else ('<div class="wrap">', '</div>')
    aside_o, aside_c = ('<aside aria-label="Filters">', '</aside>') if fx else ('<div>', '</div>')
    h_size = '<h2>Size guide</h2>' if fx else '<h3>Size guide</h3>'
    return (head(fx, "All products") + f'<body data-v="{pick(fx, "antes", "despues")}">' + banner(fx) + header(fx, "productos")
            + main_o + '<h1>All products</h1>' + f'<div class="layout">{aside_o}{filters}{aside_c}<div>{"<h2>6 handmade pieces</h2>" if fx else ""}{status}{grid}{hidden}'
            + f'<section class="block"{" aria-labelledby=\"size\"" if fx else ""}>{h_size.replace("<h2>", "<h2 id=\"size\">") if fx else h_size}{table}</section></div></div>'
            + main_c + footer(fx, "productos") + "</body></html>")


def page_producto(fx):
    pid, name, es, price, img, _ = PRODUCTS[0]
    thumbs_src = [("jarron.svg", "Moca clay vase, front view"), ("jarron-2.svg", "Moca clay vase in green glaze"), ("jarron-3.svg", "Moca clay vase in cacao finish")]
    if fx:
        thumbs = "".join(f'<button type="button" data-src="img/{src}" data-alt="{alt}" aria-pressed="{"true" if k == 0 else "false"}" aria-label="Show image {k + 1} of 3: {alt}"><img src="img/{src}" alt=""></button>' for k, (src, alt) in enumerate(thumbs_src))
        qty = ('<div class="row"><label class="field" for="qty">Quantity</label><div class="qty"><button type="button" id="qty-minus" aria-label="Decrease quantity">−</button>'
               '<input type="number" id="qty" name="qty" min="1" max="10" value="1" inputmode="numeric"><button type="button" id="qty-plus" aria-label="Increase quantity">+</button></div></div>')
        video = ('<video controls preload="metadata" width="640" height="360" aria-describedby="vid-desc"><source src="media/taller.mp4" type="video/mp4">'
                 '<track kind="captions" src="media/taller.en.vtt" srclang="en" label="English" default><track kind="subtitles" src="media/taller.es.vtt" srclang="es" label="Español"></video>'
                 '<p class="hint" id="vid-desc">Colour gradients in tamarind, mango and leaf tones while a narrator describes the workshop. <a href="media/taller.en.vtt">Transcript</a></p>')
        iframe = '<iframe src="guia.html" title="Size guide for the Moca clay vase" loading="lazy"></iframe>'
        desc = f'<p>Thrown by hand on a kick wheel in Moca, fired at 1,100 °C and finished with natural pigments. 28 cm tall. Each piece varies slightly.</p><p class="note-es" lang="es">{es}: pieza única hecha a mano, cada una con pequeñas variaciones.</p>'
    else:
        thumbs = "".join(f'<button data-src="img/{src}"{" aria-pressed=\"yes\"" if k == 0 else ""}{seed(fx, "F27 F30" if k == 0 else "F27")}><img src="img/{src}" alt=""></button>' for k, (src, _alt) in enumerate(thumbs_src))
        qty = f'<div class="row"><p><b>Quantity:</b> <span id="drag-val">1</span> <span class="hint">(drag the dot)</span></p><div class="drag"{seed(fx, "F29")}><div class="knob"></div></div></div>'
        video = f'<video controls preload="metadata" width="640" height="360"{seed(fx, "F28")}><source src="media/taller.mp4" type="video/mp4"></video>'
        iframe = f'<iframe src="guia.html"{seed(fx, "F31")}></iframe>'
        desc = f'<p class="low"{seed(fx, "F33")}>Thrown by hand on a kick wheel in Moca, fired at 1,100 °C and finished with natural pigments. 28 cm tall. Each piece varies slightly.</p>'
    status = '<p id="cart-status" class="status" role="status"></p>' if fx else '<p id="cart-status" class="status"></p>'
    main_o, main_c = ('<main id="main" class="wrap">', '</main>') if fx else ('<div class="wrap">', '</div>')
    hs = ("<h2>", "</h2>") if fx else ("<h4>", "</h4>")
    return (head(fx, name, "F32", viewport_bad=True) + f'<body data-v="{pick(fx, "antes", "despues")}">' + banner(fx) + header(fx, "producto")
            + main_o + '<div class="product"><div>'
            + f'<div class="gallery-main"><img id="main-img" src="img/{img}" alt="{thumbs_src[0][1]}" width="320" height="320"></div><div class="thumbs">{thumbs}</div></div>'
            + f'<div><h1>{name}</h1><p class="price">${price}</p>{desc}{qty}'
            + f'<p><button type="button" class="btn" data-add data-id="{pid}" data-name="{name}" data-price="{price}">Add to cart</button></p>{status}</div></div>'
            + f'<section class="block"{" aria-labelledby=\"vid-h\"" if fx else ""}>{hs[0].replace("<h2>", "<h2 id=\"vid-h\">") if fx else hs[0]}From the workshop{hs[1]}{video}</section>'
            + f'<section class="block"{" aria-labelledby=\"guide-h\"" if fx else ""}>{hs[0].replace("<h2>", "<h2 id=\"guide-h\">") if fx else hs[0]}Size guide{hs[1]}{iframe}</section>'
            + main_c + footer(fx, "producto") + "</body></html>")


def page_checkout(fx):
    fields = [("name", "Full name", "text", "name", "Enter your full name"),
              ("email", "Email", "email", "email", "Enter an email address like name@example.com"),
              ("address", "Street address", "text", "street-address", "Enter your street address"),
              ("city", "City", "text", "address-level2", "Enter your city"),
              ("phone", "Phone (optional)", "tel", "tel", "")]
    rows = ""
    for fid, label, typ, ac, msg in fields:
        req = bool(msg)
        if fx:
            req_attr = f' data-required data-err="{fid}-err" data-msg="{msg}" aria-describedby="{fid}-err" required' if req else ""
            rows += (f'<div class="row"><label class="field" for="{fid}">{label}</label>'
                     f'<input type="{typ}" id="{fid}" name="{fid}" autocomplete="{ac}"{req_attr}>'
                     + (f'<p class="err" id="{fid}-err"></p>' if req else "") + '</div>')
        else:
            bad_ac = "nombre" if fid == "name" else ac
            sd = "F34 F37" if fid == "name" else "F34"
            rows += (f'<div class="row"><span>{label}{" <span class=\"err-red\">*</span>" if req else ""}</span>'
                     f'<input type="{typ}" id="{fid}" name="{fid}" autocomplete="{bad_ac}"{" data-required" if req else ""}{seed(fx, sd)}></div>')
    if fx:
        ship = ('<fieldset aria-describedby="ship-err"><legend>Shipping method</legend>'
                '<div class="check"><input type="radio" name="ship" id="ship-std" value="std" data-required data-err="ship-err" data-msg="Choose a shipping method"><label for="ship-std">Standard, 6–9 days ($8)</label></div>'
                '<div class="check"><input type="radio" name="ship" id="ship-exp" value="exp"><label for="ship-exp">Express, 2–3 days ($24)</label></div>'
                '<p class="err" id="ship-err"></p></fieldset>')
        human = '<p class="hint">No puzzles or CAPTCHAs: we check for spam on our side.</p>'
        errors = ('<div class="err-summary" id="err-summary" tabindex="-1" hidden role="alert"><h2>There is a problem</h2><ul id="err-list"></ul></div>')
        submit = '<button class="btn" type="submit">Place order (demo)</button>'
    else:
        ship = (f'<div{seed(fx, "F39")}><p><b>Shipping method</b></p>'
                '<div class="check"><input type="radio" name="ship" id="ship-std" value="std" data-required> Standard, 6–9 days ($8)</div>'
                '<div class="check"><input type="radio" name="ship" id="ship-exp" value="exp"> Express, 2–3 days ($24)</div></div>')
        human = f'<div class="puzzle"{seed(fx, "F36")}><span>Drag the piece into the hole to prove you are human</span><div class="piece"></div><div class="hole"></div></div>'
        errors = f'<p id="errors" class="err-red"{seed(fx, "F35")}></p>'
        submit = f'<button class="btn low-btn" type="submit"{seed(fx, "F40")}>Place order</button>'
    main_o, main_c = ('<main id="main" class="wrap">', '</main>') if fx else ('<div class="wrap">', '</div>')
    confirm = '<div class="confirm" id="confirm" tabindex="-1" hidden><h2>Order placed (demo)</h2><p>No payment was taken. This is a fictional store.</p></div>'
    return (head(fx, "Checkout" if fx else "", "F38") + f'<body data-v="{pick(fx, "antes", "despues")}">' + banner(fx) + header(fx, "checkout")
            + main_o + '<h1>Checkout</h1>' + f'<p>Order: <span id="summary"></span></p>' + errors
            + f'<form id="checkout" novalidate><div class="cols-2"><div>{rows}</div><div>{ship}{human}{submit}</div></div></form>{confirm}'
            + main_c + footer(fx, "checkout") + "</body></html>")


def page_guia():
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Size guide</title>'
            '<link rel="stylesheet" href="store.css"></head><body><main class="wrap"><h1 class="visually-hidden">Size guide</h1>'
            '<p><b>Moca clay vase:</b> 28 cm tall, 16 cm wide at the base, opening 9 cm. Weight about 1.4 kg.</p></main></body></html>')


VTT_EN = "WEBVTT\n\n00:00.000 --> 00:03.800\nEvery Casa Tamarindo vase is shaped by hand in Moca.\n\n00:03.800 --> 00:08.000\nThe clay rests for three days before it meets the fire.\n"
VTT_ES = "WEBVTT\n\n00:00.000 --> 00:03.800\nCada jarrón de Casa Tamarindo se moldea a mano en Moca.\n\n00:03.800 --> 00:08.000\nEl barro reposa tres días antes de entrar al fuego.\n"


def build():
    for version, fx in (("antes", False), ("despues", True)):
        out = SITE / version
        if out.exists():
            shutil.rmtree(out)
        (out / "img").mkdir(parents=True)
        (out / "media").mkdir()
        shutil.copytree(ROOT / "assets" / "fonts", out / "fonts")
        for f in ("store.css", "store.js") + (() if fx else ("antes.css",)):
            shutil.copy(ROOT / "assets" / f, out / f)
        shutil.copy(ROOT / "assets" / "media" / "taller.mp4", out / "media" / "taller.mp4")
        (out / "media" / "taller.en.vtt").write_text(VTT_EN, encoding="utf-8")
        (out / "media" / "taller.es.vtt").write_text(VTT_ES, encoding="utf-8")
        for name, svg in IMAGES.items():
            (out / "img" / name).write_text(svg, encoding="utf-8")
        for name, fn in (("index", page_index), ("productos", page_productos), ("producto", page_producto), ("checkout", page_checkout)):
            (out / f"{name}.html").write_text(fn(fx), encoding="utf-8")
        (out / "guia.html").write_text(page_guia(), encoding="utf-8")
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "fallos_sembrados.json").write_text(json.dumps(
        [{"id": i, "page": p, "wcag": w, "rule": r, "description": d} for i, p, w, r, d in SEEDED], indent=2), encoding="utf-8")
    print("ok: tienda antes/despues en", SITE)


if __name__ == "__main__":
    build()
