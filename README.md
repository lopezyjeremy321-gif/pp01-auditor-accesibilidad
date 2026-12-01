# Auditor WCAG 2.2 AA (PP01) · 40 barreras sembradas, 40 encontradas, 0 restantes

Tienda demo "Casa Tamarindo" en dos versiones (con 40 barreras de accesibilidad a propósito y corregida), un motor de auditoría (Playwright + axe-core 4.14 + 11 comprobaciones propias), informes en inglés y español (HTML y PDF), modo prospección y monitoreo semanal.

Demo desplegada: https://pp01-wcag-auditor.vercel.app · en español: https://pp01-wcag-auditor.vercel.app/es/
- Tienda antes: https://pp01-wcag-auditor.vercel.app/antes/
- Tienda después: https://pp01-wcag-auditor.vercel.app/despues/
- Informe: https://pp01-wcag-auditor.vercel.app/informe/antes/es.html

> **Es una demo**: Casa Tamarindo es una tienda inventada; no hay pagos reales ni datos de clientes. El auditor solo se usa con la tienda demo, sitios propios o con autorización escrita.

![Escritorio claro](docs/capturas/escritorio-claro.png)
![Móvil oscuro](docs/capturas/movil-oscuro.png)
![Tienda después](docs/capturas/tienda-despues.png)
![Informe](docs/capturas/informe-antes.png)

## Por qué importa
- UsableNet contó 5.114 demandas de accesibilidad digital en EE. UU. en 2025, ~64 % contra empresas con menos de $25M de facturación.
- La Ley Europea de Accesibilidad aplica al comercio electrónico B2C desde el 28 de junio de 2025.
- La FTC multó a accesiBe con $1M (2025) por afirmar que su overlay hacía cumplir WCAG.

## Resultados medidos (`verificacion/resultados.json`)
| Métrica | Valor |
|---|---|
| Barreras sembradas detectadas | 40 / 40 |
| Hallazgos automáticos en la tienda corregida | 0 |
| Compra completa solo con teclado (tienda corregida) | funciona |
| Tipos de problema / instancias en la tienda rota | 33 / 193 |
| Lighthouse accesibilidad (caso, tienda, informe) | 100 / 100 / 100 ([docs/lighthouse](docs/lighthouse)) |
| Pruebas unitarias | 8/8 OK |

Yo sembré las barreras y escribí el detector: es el mejor caso. En sitios reales las herramientas automáticas encuentran solo una parte, por eso cada auditoría incluye una revisión manual de 12 puntos (teclado, NVDA/VoiceOver, zoom, reflow).

## Arquitectura
```
store/build_store.py ──► site/antes/ (40 barreras, marcadas data-seed) y site/despues/ (corregida)
auditor/engine.py    ──► páginas × estados (menú, diálogo, formulario con errores)
                         axe-core 4.14 + checks.js (foco visible, foco en diálogos, carrusel,
                         subtítulos, idioma de fragmentos, teclado, arrastre, CAPTCHA,
                         errores, tablas, grupos de opciones)
auditor/report.py    ──► HTML + PDF en EN y ES, con captura y arreglo por hallazgo
auditor/cli.py       ──► audit · report · compare (monitoreo semanal) · prospect (solo la página de inicio)
```

## Cómo correrlo
```
pip install -r requirements.txt && python -m playwright install chromium
python store/build_store.py
python scripts/verify.py
python scripts/build_case.py
python -m unittest discover -s tests -t .
```

**Aviso legal.** This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance.

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
