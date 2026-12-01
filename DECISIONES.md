# Decisiones · PP01

1. **Tienda en HTML estático generado por Python, no Next.js/Astro.** Las dos versiones salen de una sola fuente con `pick(fx, malo, bueno)`; así cada barrera y su arreglo quedan uno al lado del otro y no hay que mantener dos apps.
2. **Carpetas `antes/` y `despues/` en lugar de ramas git**: el proyecto no está en un repo todavía. Al subirlo a GitHub se puede crear la rama `antes` desde la generación con fallos.
3. **`data-seed` por barrera**: la detección se mide por elemento exacto (regla + nodo marcado), no por "apareció la regla en la página", para que el 100 % no sea inflado.
4. **11 comprobaciones propias** para lo que axe no prueba (foco visible, foco en diálogos, carrusel, subtítulos, idioma de fragmentos, teclado, arrastre, CAPTCHA, errores, tablas, grupos de opciones). Son heurísticas y se confirman a mano.
5. **`<dialog>` nativo**: el foco puede salir hacia el navegador (eso es correcto); la comprobación solo marca fuga si el foco cae en la página de detrás.
6. **Atkinson Hyperlegible** como letra de texto: fue diseñada para baja visión y cuenta la historia del proyecto. Calistoga da calidez artesanal a la tienda; Syne + verde lima dan al caso un tono de "informe con carácter".
7. **Voz del video con TTS de Windows** (Zira) y subtítulos EN/ES hechos a mano. Para el video promocional se recomienda voz real de Jeremy.
8. **CSP estricta** (`script-src 'self'`, `style-src 'self'`): ningún estilo ni script en línea.
