"""Metadatos de reglas: criterio WCAG, título EN/ES, severidad y arreglo sugerido con código."""
import re

AXE_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]

# Reglas de axe marcadas "best-practice": criterio WCAG con el que se relacionan.
BP_RELATED = {"region": "1.3.1", "heading-order": "1.3.1", "empty-heading": "1.3.1", "landmark-one-main": "1.3.1",
              "page-has-heading-one": "1.3.1", "landmark-unique": "1.3.1", "tabindex": "2.4.3", "skip-link": "2.4.1",
              "landmark-no-duplicate-banner": "1.3.1", "landmark-complementary-is-top-level": "1.3.1", "meta-viewport-large": "1.4.4"}

CUSTOM = {
    "jp-carousel-pause": ("2.2.2", "serious", "Moving content has no pause control", "Contenido en movimiento sin control de pausa",
                          "Add a visible Pause/Play button, stop rotation on focus or hover, and do not autoplay when the user prefers reduced motion.",
                          "Agrega un botón visible de Pausa/Reproducir, detén la rotación al recibir foco y no la inicies si el usuario prefiere menos movimiento.",
                          '<button type="button" aria-label="Pause slideshow">Pause</button>'),
    "jp-modal-focus": ("2.4.3", "serious", "Dialog does not manage keyboard focus", "El diálogo no gestiona el foco del teclado",
                       "Use a native <dialog> opened with showModal(), or move focus into the dialog, keep it there while open and return it to the opener on close.",
                       "Usa un <dialog> nativo abierto con showModal(), o mueve el foco dentro del diálogo, mantenlo ahí mientras esté abierto y devuélvelo al botón al cerrar.",
                       '<dialog id="newsletter" aria-labelledby="nl-title">…</dialog>\n<script>openBtn.onclick = () => dialog.showModal();</script>'),
    "jp-focus-visible": ("2.4.7", "serious", "Keyboard focus is not visible", "El foco del teclado no es visible",
                         "Never remove outlines without a replacement. Give every interactive element a clear :focus-visible style with at least 3:1 contrast.",
                         "No quites el contorno sin reemplazo. Da a cada elemento interactivo un estilo :focus-visible claro con contraste de al menos 3:1.",
                         ":focus-visible { outline: 3px solid var(--focus); outline-offset: 3px; }"),
    "jp-lang-parts": ("3.1.2", "moderate", "Passage in another language is not marked", "Fragmento en otro idioma sin marcar",
                      "Wrap text in another language with the lang attribute so screen readers switch pronunciation.",
                      "Marca el texto en otro idioma con el atributo lang para que el lector de pantalla cambie la pronunciación.",
                      '<p lang="es">Todas nuestras piezas se hacen a mano…</p>'),
    "jp-table-headers": ("1.3.1", "serious", "Data table has no header cells", "Tabla de datos sin celdas de encabezado",
                         "Use <th> with scope for column and row headers, and add a <caption>.",
                         "Usa <th> con scope para los encabezados de columna y fila, y agrega un <caption>.",
                         '<table><caption>Hat sizes</caption><tr><th scope="col">Size</th>…</tr></table>'),
    "jp-keyboard": ("2.1.1", "critical", "Clickable element cannot be reached with the keyboard", "Elemento clicable inalcanzable con el teclado",
                    "Use a real <button> (or <a href>) instead of a clickable div or span.",
                    "Usa un <button> real (o un <a href>) en lugar de un div o span clicable.",
                    '<button type="button" class="btn">Add <span class="visually-hidden">Moca clay vase</span> to cart</button>'),
    "jp-video-captions": ("1.2.2", "critical", "Video has no captions", "Video sin subtítulos",
                          "Add a captions track (and Spanish subtitles if the audience is bilingual) and offer a transcript.",
                          "Agrega una pista de subtítulos (y subtítulos en español si el público es bilingüe) y ofrece la transcripción.",
                          '<track kind="captions" src="taller.en.vtt" srclang="en" label="English" default>'),
    "jp-drag-alternative": ("2.5.7", "serious", "Dragging is the only way to operate the control", "Arrastrar es la única forma de usar el control",
                            "Offer single-pointer and keyboard alternatives, such as − / + buttons and a number field.",
                            "Ofrece alternativas de un solo toque y de teclado, como botones − / + y un campo numérico.",
                            '<button aria-label="Decrease quantity">−</button><input type="number" id="qty"><button aria-label="Increase quantity">+</button>'),
    "jp-cognitive-auth": ("3.3.8", "serious", "Puzzle or cognitive test required to complete the task", "Se exige un rompecabezas o prueba cognitiva para terminar",
                          "Remove the puzzle. Use invisible spam checks (honeypot, rate limits, server-side scoring) instead.",
                          "Quita el rompecabezas. Usa controles invisibles contra spam (campo trampa, límites de envío, puntuación en el servidor).",
                          "<!-- no CAPTCHA: server-side rate limit + honeypot field -->"),
    "jp-form-errors": ("3.3.1", "serious", "Error messages are not tied to their fields", "Los mensajes de error no están asociados a sus campos",
                       "Mark invalid fields with aria-invalid, link each message with aria-describedby, and show an error summary that receives focus.",
                       "Marca los campos inválidos con aria-invalid, enlaza cada mensaje con aria-describedby y muestra un resumen de errores que reciba el foco.",
                       '<input id="email" aria-invalid="true" aria-describedby="email-err">\n<p class="err" id="email-err">Enter an email address like name@example.com</p>'),
    "jp-radio-group": ("1.3.1", "moderate", "Radio buttons have no group label", "Botones de opción sin etiqueta de grupo",
                       "Wrap the radios in a <fieldset> with a <legend>, and give each radio a <label>.",
                       "Agrupa las opciones en un <fieldset> con <legend> y da a cada una su <label>.",
                       '<fieldset><legend>Shipping method</legend>…</fieldset>'),
}

# Títulos en español y arreglos para las reglas de axe más comunes.
AXE_ES = {
    "image-alt": ("Imagen sin texto alternativo", "Agrega alt que describa la función de la imagen; alt=\"\" si es decorativa.", '<img src="logo.svg" alt="Casa Tamarindo, home">'),
    "button-name": ("Botón sin nombre accesible", "Da al botón texto visible o un aria-label; marca el icono con aria-hidden.", '<button aria-label="Close"><svg aria-hidden="true">…</svg></button>'),
    "link-name": ("Enlace sin nombre accesible", "Da al enlace texto o aria-label que diga a dónde lleva.", '<a href="…" aria-label="Casa Tamarindo on Instagram">…</a>'),
    "color-contrast": ("Contraste de texto insuficiente", "Sube el contraste a 4.5:1 (3:1 en texto grande) usando los tokens de color aprobados.", "color: var(--fg); /* 4.5:1 o más */"),
    "html-has-lang": ("La página no declara su idioma", "Agrega lang al elemento html.", '<html lang="en">'),
    "document-title": ("La página no tiene título", "Agrega un <title> único y descriptivo.", "<title>Checkout · Casa Tamarindo</title>"),
    "label": ("Campo de formulario sin etiqueta", "Asocia un <label for> visible a cada campo.", '<label for="email">Email</label><input id="email" type="email">'),
    "select-name": ("Lista desplegable sin etiqueta", "Asocia un <label for> a la lista.", '<label for="sort">Sort by</label><select id="sort">…</select>'),
    "region": ("Contenido fuera de las regiones de la página", "Coloca todo el contenido dentro de header, nav, main, aside o footer.", "<main id=\"main\">…</main>"),
    "tabindex": ("tabindex positivo altera el orden de tabulación", "Usa tabindex=\"0\" o el orden natural del HTML.", '<button>Get 10% off</button>'),
    "heading-order": ("Niveles de encabezado saltados", "Usa los encabezados en orden (h1, h2, h3) sin saltar niveles.", "<h2>Featured this week</h2>"),
    "aria-required-children": ("Rol ARIA sin los hijos que exige", "No uses role=\"menu\" para navegación: usa una lista con enlaces y un botón con aria-expanded.", '<button aria-expanded="false" aria-controls="shop-menu">Shop</button><ul id="shop-menu">…</ul>'),
    "target-size": ("Objetivo táctil demasiado pequeño", "Haz que los controles midan al menos 24×24 px (mejor 44×44) o sepáralos.", ".social a { width: 44px; height: 44px; }"),
    "empty-heading": ("Encabezado vacío", "Elimina el encabezado vacío; usa márgenes para el espacio.", "<!-- sin <h2></h2> -->"),
    "list": ("Lista con hijos no válidos", "Dentro de <ul> solo van <li>.", '<ul class="grid"><li class="card">…</li></ul>'),
    "aria-hidden-focus": ("Elemento enfocable dentro de aria-hidden", "Quita aria-hidden o saca el enlace de esa región.", '<p>Free shipping over $120. <a href="#ship">Shipping info</a></p>'),
    "aria-valid-attr-value": ("Atributo ARIA con valor no válido", "Usa los valores permitidos (aria-pressed=\"true\" o \"false\").", '<button aria-pressed="true">…</button>'),
    "frame-title": ("iframe sin título", "Da al iframe un title que describa su contenido.", '<iframe src="guia.html" title="Size guide"></iframe>'),
    "meta-viewport": ("El viewport impide hacer zoom", "Quita user-scalable=no y maximum-scale.", '<meta name="viewport" content="width=device-width, initial-scale=1">'),
    "autocomplete-valid": ("Valor de autocomplete no válido", "Usa los tokens estándar (name, email, street-address, tel).", '<input autocomplete="name">'),
    "landmark-one-main": ("La página no tiene región principal", "Envuelve el contenido principal en <main>.", '<main id="main">…</main>'),
    "page-has-heading-one": ("La página no tiene h1", "Agrega un h1 que describa la página.", "<h1>Checkout</h1>"),
    "nested-interactive": ("Controles interactivos anidados", "No metas un control dentro de otro.", "<button>…</button>"),
    "landmark-unique": ("Regiones repetidas sin nombre distinto", "Da un aria-label distinto a cada región del mismo tipo.", '<nav aria-label="Main">'),
}

AXE_EN_FIX = {
    "image-alt": "Add alt text that describes the image's purpose; use alt=\"\" only for decoration.",
    "button-name": "Give the button visible text or an aria-label, and hide the icon with aria-hidden.",
    "link-name": "Give the link text or an aria-label that says where it goes.",
    "color-contrast": "Raise contrast to 4.5:1 (3:1 for large text) using the approved color tokens.",
    "html-has-lang": "Add a lang attribute to the html element.",
    "document-title": "Add a unique, descriptive <title>.",
    "label": "Associate a visible <label for> with every field.",
    "select-name": "Associate a <label for> with the select.",
    "region": "Place all content inside header, nav, main, aside or footer landmarks.",
    "tabindex": "Use tabindex=\"0\" or the natural HTML order instead of positive values.",
    "heading-order": "Use headings in order (h1, h2, h3) without skipping levels.",
    "aria-required-children": "Do not use role=\"menu\" for site navigation: use a list of links and a disclosure button with aria-expanded.",
    "target-size": "Make controls at least 24×24 px (44×44 is better) or space them apart.",
    "empty-heading": "Remove empty headings; use margins for spacing.",
    "list": "Only <li> elements may be direct children of <ul>.",
    "aria-hidden-focus": "Remove aria-hidden or move the focusable element out of that region.",
    "aria-valid-attr-value": "Use allowed values (aria-pressed=\"true\" or \"false\").",
    "frame-title": "Give the iframe a title that describes its content.",
    "meta-viewport": "Remove user-scalable=no and maximum-scale.",
    "autocomplete-valid": "Use standard tokens (name, email, street-address, tel).",
    "landmark-one-main": "Wrap the main content in <main>.",
    "page-has-heading-one": "Add an h1 that describes the page.",
    "nested-interactive": "Do not nest one interactive control inside another.",
    "landmark-unique": "Give each landmark of the same type a distinct aria-label.",
}

SEVERITY_ORDER ={"critical": 0, "serious": 1, "moderate": 2, "minor": 3}


def wcag_from_tags(rule, tags):
    out = []
    for t in tags:
        m = re.match(r"^wcag(\d)(\d)(\d+)$", t)
        if m:
            out.append(".".join(m.groups()))
    if not out and rule in BP_RELATED:
        out.append(BP_RELATED[rule] + " (best practice)")
    return out or ["best practice"]


def meta(rule, lang, help_en=""):
    """Título, arreglo y código para una regla en el idioma pedido."""
    if rule in CUSTOM:
        _w, _sev, en, es, fix_en, fix_es, code = CUSTOM[rule]
        return {"title": en if lang == "en" else es, "fix": fix_en if lang == "en" else fix_es, "code": code}
    es = AXE_ES.get(rule)
    if lang == "es" and es:
        return {"title": es[0], "fix": es[1], "code": es[2]}
    fix = AXE_EN_FIX.get(rule) if lang == "en" else None
    return {"title": help_en or rule,
            "fix": fix or ("See the linked rule documentation for the fix." if lang == "en" else "Consulta la documentación de la regla para el arreglo."),
            "code": es[2] if es else ""}
