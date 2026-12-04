---
title: "Auditor WCAG 2.2 para tiendas en línea | Jeiperd"
description: "Caso: un auditor WCAG 2.2 AA (Playwright y axe-core) halló 40 de 40 barreras sembradas en una tienda demo. Mira el antes y el después. Agenda 15 min."
url: "https://pp01-wcag-auditor.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

# Auditor WCAG 2.2 para tiendas en línea: 40 de 40 barreras encontradas

Construí una tienda ficticia de artesanía dominicana, la rompí de 40 formas realistas y después construí la herramienta que encuentra las barreras y la versión corregida que pasa. Todo lo de abajo lo midió un script; nada es estimado.

40/40

barreras sembradas detectadas

100%

tasa de detección

0

problemas tras corregir

✓

compra solo con teclado: funciona

## Antes / Después

### Antes: la tienda rota

193 instancias de 33 tipos de problema en 4 páginas y sus estados interactivos. Intenta comprar un jarrón solo con la tecla Tab.

[Abrir la tienda](../antes/)[Report (EN)](../informe/antes/en.html)[Informe (ES)](../informe/antes/es.html)[PDF](../informe/antes/auditoria-es.pdf)

### Después: la tienda corregida

Mismo diseño y contenido. 0 hallazgos automáticos, compra completa con teclado, subtítulos en EN y ES, sin rompecabezas CAPTCHA.

[Abrir la tienda](../despues/)[Report (EN)](../informe/despues/en.html)[Informe (ES)](../informe/despues/es.html)[PDF](../informe/despues/auditoria-es.pdf)

## Por qué le importa al dueño de la tienda

- UsableNet contó 5.114 demandas de accesibilidad digital en EE. UU. en 2025; cerca del 64 % contra empresas con menos de $25M de facturación. [Fuente](https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text)
- La Ley Europea de Accesibilidad aplica desde el 28 de junio de 2025 al comercio electrónico B2C; solo se eximen las microempresas que prestan servicios (menos de 10 empleados y €2M). [Fuente](https://eur-lex.europa.eu/eli/dir/2019/882/oj)
- La FTC multó a accesiBe con $1M en 2025 por decir que su overlay hacía cumplir WCAG. Los overlays no son la solución. [Fuente](https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million)

## Cómo funciona el auditor

-

### Recorre páginas y estados

Playwright abre cada página y luego el menú, el diálogo y el formulario con errores, porque muchas barreras solo existen en esos estados.

-

### axe-core + 11 comprobaciones propias

axe-core cubre la parte basada en reglas; las comprobaciones propias cubren foco visible, foco en diálogos, movimiento, subtítulos, idioma de fragmentos, arrastre y pruebas cognitivas.

-

### Evidencia y arreglos

Cada hallazgo trae captura, el HTML que falla, el criterio WCAG y el arreglo en código, en inglés y en español.

-

### Revisión manual y monitoreo

Lista manual de 12 puntos (teclado, NVDA/VoiceOver, zoom, reflow) y re-auditoría semanal que avisa de regresiones.

## Las 40 barreras sembradas

| ID | WCAG | Barrera | Página | Detectada |
| F01 | 3.1.1 | La página no declara idioma | index | sí |
| F02 | 1.1.1 | Logo sin texto alternativo | index | sí |
| F03 | 4.1.2 | Botón de carrito solo con icono, sin nombre | index | sí |
| F04 | 1.4.3 | Subtítulo del inicio con bajo contraste | index | sí |
| F05 | 2.2.2 | Carrusel que rota sin poder pausarlo | index | sí |
| F06 | 1.1.1 | Imagen del carrusel sin alt | index | sí |
| F07 | 2.4.3 | El modal del boletín no mueve ni retiene el foco | index | sí |
| F08 | 4.1.2 | Botón de cerrar del modal sin nombre | index | sí |
| F09 | 4.1.2 | Campo de email sin etiqueta | index | sí |
| F10 | 2.4.4 | Iconos sociales sin nombre | index | sí |
| F11 | 1.3.1 | Contenido fuera de las regiones | index | sí |
| F12 | 2.4.7 | Contorno de foco eliminado en todo el sitio | index | sí |
| F13 | 2.4.3 | tabindex positivo rompe el orden | index | sí |
| F14 | 3.1.2 | Párrafo en español sin lang=es | index | sí |
| F15 | 1.3.1 | Encabezados saltan de h1 a h4 | index | sí |
| F16 | 1.3.1 | role=menu con enlaces simples | index | sí |
| F17 | 2.5.8 | Iconos sociales de 14 px muy juntos | index | sí |
| F18 | 1.3.1 | Encabezado vacío como espaciador | index | sí |
| F19 | 4.1.2 | Casillas de filtro sin etiqueta | productos | sí |
| F20 | 4.1.2 | Lista de orden sin etiqueta | productos | sí |
| F21 | 1.1.1 | Imágenes de productos sin alt | productos | sí |
| F22 | 1.4.3 | Precios con bajo contraste | productos | sí |
| F23 | 1.3.1 | Tabla de tallas sin encabezados | productos | sí |
| F24 | 2.1.1 | Botones 'Add' hechos con div, sin teclado | productos | sí |
| F25 | 1.3.1 | Lista con hijos div | productos | sí |
| F26 | 4.1.2 | Enlace enfocable dentro de aria-hidden | productos | sí |
| F27 | 4.1.2 | Miniaturas de galería sin nombre | producto | sí |
| F28 | 1.2.2 | Video sin subtítulos | producto | sí |
| F29 | 2.5.7 | La cantidad solo se cambia arrastrando | producto | sí |
| F30 | 4.1.2 | aria-pressed con valor inválido | producto | sí |
| F31 | 4.1.2 | iframe de la guía sin título | producto | sí |
| F32 | 1.4.4 | El viewport bloquea el zoom | producto | sí |
| F33 | 1.4.3 | Descripción con bajo contraste | producto | sí |
| F34 | 4.1.2 | Campos del pago sin etiqueta | checkout | sí |
| F35 | 3.3.1 | Errores no asociados a sus campos | checkout | sí |
| F36 | 3.3.8 | Rompecabezas obligatorio para pagar | checkout | sí |
| F37 | 1.3.5 | Valor de autocomplete inválido | checkout | sí |
| F38 | 2.4.2 | Página sin título | checkout | sí |
| F39 | 1.3.1 | Opciones de envío sin etiqueta de grupo | checkout | sí |
| F40 | 1.4.3 | Botón 'Place order' con bajo contraste | checkout | sí |

## Límites, con honestidad

Yo sembré estas barreras y construí el detector, así que el 100 % aquí es el mejor caso. En sitios reales las herramientas automáticas solo encuentran una parte de los problemas; por eso cada auditoría incluye la revisión manual y la prueba con lector de pantalla.

This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance.
Este informe documenta hallazgos de conformidad en un momento dado. No es una certificación legal ni una garantía de cumplimiento.

## ¿Lo quieres para tu tienda?

Audito, corrijo y monitoreo WCAG 2.2 AA en tiendas en línea, en inglés y en español.

[Agenda una llamada de 15 minutos](https://cal.com/viralclip-studio/15min)

## Preguntas frecuentes

### ¿Qué revisa este auditor WCAG además de lo que encuentra axe-core?

Once comprobaciones propias: visibilidad del foco, foco en diálogos, contenido en movimiento, subtítulos, idioma de partes, arrastre y pruebas cognitivas. También abre menús, diálogos y formularios con errores, porque muchas barreras solo existen en esos estados.

### ¿Una auditoría automática de accesibilidad encuentra todas las barreras de mi tienda real?

No. En sitios reales las herramientas automáticas encuentran solo una parte; el 100 % de aquí es el mejor caso porque sembré las barreras y construí el detector. Por eso cada auditoría incluye una lista de revisión manual de 12 puntos y una pasada con lector de pantalla.

### ¿Qué recibo por cada problema de accesibilidad que encuentra la auditoría en mi tienda?

Una captura, el HTML que falla, el criterio WCAG y un arreglo de código, en español e inglés. Después, una reauditoría semanal puede señalar regresiones.

### ¿Casa Tamarindo es una tienda real o un cliente?

No. Casa Tamarindo es una tienda de artesanía dominicana ficticia creada para este caso, y no se usaron datos de clientes reales.

### ¿Un widget de accesibilidad tipo overlay puede arreglar mi tienda en vez de una auditoría?

No, los overlays no son un arreglo. La FTC multó a accessiBe con 1 millón de dólares en 2025 por decir que su overlay hacía los sitios conformes con WCAG.

### ¿El informe de la auditoría significa que mi tienda cumple legalmente?

No. El informe documenta hallazgos de conformidad en un momento dado; no es un aval legal ni una promesa de cumplimiento.

### ¿Qué significa que una tienda en línea siga WCAG 2.2 nivel AA?

WCAG 2.2 son las pautas de accesibilidad web del W3C, y AA es el nivel intermedio que suelen tomar como referencia empresas y normas. Cubre cosas como contraste, uso con teclado, textos alternativos, subtítulos y formularios comprensibles.

### ¿Cuántas barreras de accesibilidad encontró el auditor en la tienda demo?

Las 40 barreras sembradas a propósito, es decir, el 40 de 40, y tras corregirlas quedaron 0 hallazgos automáticos. Lo midió un script, no es una estimación.

### ¿Cuántos problemas de accesibilidad tenía en total la tienda rota?

193 instancias de 33 tipos de problema repartidas en 4 páginas y sus estados interactivos, porque una misma barrera se repite en muchos elementos.

### ¿Qué páginas de la tienda Casa Tamarindo revisó la auditoría?

La de inicio, el listado de productos, la ficha de producto y el pago, cada una también con su menú abierto, su diálogo abierto o su formulario con errores.

### ¿Se puede comprar en la tienda corregida usando solo el teclado?

Sí, la compra completa funciona solo con teclado en la versión corregida. En la versión rota, por ejemplo, los botones de añadir estaban hechos con div y no respondían al teclado.

### ¿Qué puntuación de accesibilidad de Lighthouse sacaron el caso, la tienda y el informe?

100 de 100 en los tres: la página del caso, la tienda corregida y el informe. Lighthouse es una señal útil, pero no sustituye la revisión manual.

### ¿Qué herramientas usa por dentro este auditor de accesibilidad?

Playwright con Chromium para abrir las páginas y sus estados, axe-core 4.14 para las reglas automáticas y 11 comprobaciones propias para lo que axe no prueba.

### ¿Las comprobaciones propias del auditor pueden dar falsos positivos?

Pueden, porque son heurísticas; por eso cada hallazgo de esas comprobaciones se confirma a mano antes de darlo por bueno.

### ¿Cómo se sabe que la tasa de detección del 100 % no está inflada?

Cada barrera está marcada en el elemento exacto y la detección cuenta solo si la regla apunta a ese nodo, no si la regla aparece en cualquier parte de la página.

### ¿En qué formato y en qué idiomas llega el informe de accesibilidad?

En HTML y en PDF, en inglés y en español. Puede ver el informe de ejemplo de la tienda rota y el de la tienda corregida desde la página del caso.

### ¿Qué incluye la lista de revisión manual de 12 puntos?

Compra solo con teclado, orden y visibilidad del foco, lector de pantalla, zoom y reflow, espaciado de texto, calidad del alt, subtítulos, contenido en español, mensajes de error, parpadeo, tamaño de objetivos táctiles y ayuda en el mismo sitio.

### ¿Con qué lectores de pantalla se prueba la tienda en la revisión manual?

Con NVDA en Firefox y VoiceOver en Safari, revisando nombres, roles, estados y anuncios de cada control.

### ¿Qué es el reflow y por qué se prueba la tienda con zoom al 400 %?

Reflow significa que el contenido se reacomoda sin perderse ni obligar a desplazarse en horizontal a 320 px CSS. Se prueba al 200 % y al 400 % porque mucha gente con baja visión navega así.

### ¿Cómo funciona el monitoreo semanal de accesibilidad?

Se vuelve a auditar el sitio y se compara con la auditoría anterior; si aparecen problemas nuevos, la comparación falla y avisa. En la demo corre cada lunes con GitHub Actions sobre la tienda corregida.

### ¿Qué es el modo prospección del auditor WCAG?

Una revisión automática y parcial de una sola página, la de inicio, con una visita como un visitante normal: respeta robots.txt, no rastrea ni envía formularios y genera un PDF de 2 páginas. No es una auditoría.

### ¿El auditor detecta si mi tienda tiene instalado un widget overlay de accesibilidad?

Sí, el modo prospección reconoce overlays conocidos como accessiBe, UserWay, AudioEye o EqualWeb y lo anota en el PDF, recordando que un overlay no hace que un sitio sea conforme con WCAG.

### ¿Puedo usar este auditor para revisar el sitio de otra empresa?

Solo la tienda demo, sitios propios o sitios con autorización escrita de su dueño. El modo prospección se limita a una visita a la página de inicio.

### ¿El auditor WCAG es de código abierto?

Sí, el código se publica con licencia MIT, así que puede leerlo y ejecutarlo en sus propios sitios.

### ¿Cómo ejecuto yo mismo el auditor de accesibilidad en mi computadora?

Instala las dependencias con pip, instala Chromium con Playwright y usa el comando audit con la URL base y un archivo de configuración; después report genera el informe y compare detecta regresiones.

### ¿La tienda demo Casa Tamarindo procesa pagos reales?

No. No hay pagos reales ni datos de clientes; el formulario de pago existe solo para mostrar barreras como campos sin etiqueta o errores mal asociados.

### ¿Por qué el texto con bajo contraste es un problema de accesibilidad?

Porque cuesta leerlo con baja visión, con sol en la pantalla o en monitores malos. El criterio 1.4.3 pide en general un contraste de 4,5 a 1 para texto normal y de 3 a 1 para texto grande.

### ¿Por qué un carrusel que rota solo y no se puede pausar incumple WCAG?

El criterio 2.2.2 pide poder pausar, detener u ocultar el contenido que se mueve solo durante más de unos segundos, porque distrae y no deja leer a tiempo a muchas personas.

### ¿Un CAPTCHA de rompecabezas en el pago es una barrera de accesibilidad?

Sí. El criterio 3.3.8 de WCAG 2.2 pide no exigir una prueba cognitiva, como resolver un rompecabezas, sin ofrecer una alternativa. La tienda corregida pasa sin rompecabezas.

### ¿Qué pide WCAG 2.2 cuando una acción solo se puede hacer arrastrando?

El criterio 2.5.7 pide una alternativa con un solo puntero, como botones de más y menos. En la tienda rota la cantidad solo se cambiaba arrastrando.

### ¿Qué tamaño mínimo deben tener los botones e iconos táctiles según WCAG 2.2?

El criterio 2.5.8 pide en general objetivos de al menos 24 por 24 px CSS o suficiente espacio entre ellos. En la tienda rota los iconos sociales medían 14 px y estaban muy juntos.

### ¿Qué pasa si mi sitio quita el contorno de foco con CSS?

Quien navega con teclado deja de ver dónde está, y eso incumple el criterio 2.4.7. Es la barrera F12 de la tienda demo y se arregla dando al foco un estilo visible en lugar de eliminarlo.

### ¿Por qué una tienda bilingüe debe marcar el idioma de cada parte del texto?

Para que el lector de pantalla pronuncie bien: la página declara su idioma (3.1.1) y los fragmentos en otro idioma llevan su propio lang (3.1.2). Si no, un párrafo en español se lee con voz inglesa.

### ¿Necesitan subtítulos los videos de producto de mi tienda?

Sí, el criterio 1.2.2 pide subtítulos para el audio de los videos grabados. La tienda corregida trae subtítulos en inglés y en español.

### ¿Por qué no se debe bloquear el zoom en la etiqueta viewport del móvil?

Porque impide ampliar el texto a quien lo necesita, y eso choca con el criterio 1.4.4 de cambio de tamaño del texto. Es la barrera F32 de la tienda demo.

### ¿Cómo deben mostrarse los errores del formulario de pago para ser accesibles?

Cada error debe identificarse en texto y quedar asociado a su campo (3.3.1), explicar cómo corregirlo y no borrar lo que la persona ya escribió.

### ¿Qué texto alternativo necesitan las imágenes de productos?

Un alt que describa la función o el producto (1.1.1); las imágenes solo decorativas se ocultan a los lectores de pantalla. La revisión manual comprueba la calidad del alt, no solo que exista.

### ¿Qué dice la Ley Europea de Accesibilidad sobre las tiendas en línea?

Aplica al comercio electrónico B2C desde el 28 de junio de 2025, y solo se eximen las microempresas de servicios con menos de 10 empleados y €2M. Esto no es asesoría legal; consulte su caso con un abogado.

### ¿Importa que los encabezados de mi tienda salten de h1 a h4?

Sí, porque quien usa lector de pantalla navega por encabezados y un salto así sugiere secciones que no existen (1.3.1). Los niveles deben seguir la estructura real, y no se usan encabezados vacíos como espaciadores.

### ¿Una tienda pequeña está a salvo de reclamos de accesibilidad por ser pequeña?

No conviene asumirlo: según la cifra de UsableNet que cita la página, cerca del 64 % de las demandas de 2025 en EE. UU. fueron contra empresas con menos de $25M de facturación. Para su caso concreto, consulte a un abogado.

### ¿Cómo contrato una auditoría de accesibilidad para mi tienda en línea?

Agendando una llamada de 15 minutos desde la página. El servicio audita, corrige y monitorea WCAG 2.2 AA en tiendas en línea, en inglés y en español.

### ¿Además de auditar, también corriges los problemas de accesibilidad de mi tienda?

Sí, el servicio cubre auditar, corregir y monitorear. En el caso demo, la tienda corregida mantiene el mismo diseño y contenido y pasa de 40 barreras a 0 hallazgos automáticos.

### ¿Qué añade una auditoría completa frente a la revisión rápida de una página?

Revisa cada plantilla y estado (menús, carrito, pago, formularios), prueba con teclado y lector de pantalla, entrega una lista priorizada de arreglos con código y vuelve a probar tras corregir.

### ¿Cero hallazgos automáticos significa que mi sitio ya es accesible?

No. Significa que las reglas automáticas no encontraron nada; antes de declarar conformidad hay que completar la lista de revisión manual, porque muchas barreras solo las juzga una persona.

### ¿Puedo ver un informe de auditoría WCAG de ejemplo antes de contratar?

Sí, la página enlaza el informe de la tienda rota y el de la corregida, en HTML y PDF, en inglés y español. Son de la tienda ficticia Casa Tamarindo.

### ¿Qué cambió entre la tienda antes y después de la corrección?

Mismo diseño y contenido, pero con 0 hallazgos automáticos, compra completa con teclado, subtítulos en inglés y español y sin rompecabezas CAPTCHA en el pago.

### ¿Qué criterios nuevos trae WCAG 2.2 frente a WCAG 2.1?

Entre otros, foco no tapado, alternativa al arrastre (2.5.7), tamaño mínimo de objetivo (2.5.8), ayuda consistente (3.2.6) y autenticación accesible (3.3.8). Varios aparecen entre las barreras de la tienda demo.

### ¿Por qué un botón hecho con div no funciona para usuarios de teclado?

Un div no recibe foco ni responde a Enter o Espacio por defecto, así que incumple el criterio 2.1.1. Se arregla usando un elemento button real.

### ¿Qué pasa cuando un modal no mueve ni retiene el foco del teclado?

Quien usa teclado o lector de pantalla queda detrás del modal sin saber que se abrió, lo que rompe el orden del foco (2.4.3). La comprobación propia marca fuga si el foco cae en la página de detrás.

### ¿Un campo de correo sin etiqueta es un problema aunque tenga texto de ejemplo?

Sí, el campo necesita un nombre accesible, normalmente un label asociado; el texto de ejemplo desaparece al escribir y no siempre lo anuncian los lectores de pantalla. En la demo es la barrera F09.
