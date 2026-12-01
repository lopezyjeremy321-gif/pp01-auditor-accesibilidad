# AGENTS.md · PP01 Auditor WCAG 2.2 AA

Tienda demo "Casa Tamarindo" en versión antes (40 barreras sembradas) y después (corregida), motor de auditoría (Playwright + axe-core 4.14 + 11 comprobaciones propias), informes EN/ES en HTML y PDF, modo prospección y monitoreo semanal.

## Comandos
Python: `D:\ClaudeBrain\Videos\Hacer Dinero Digital\proyectos\jeiperd-core\.venv\Scripts\python.exe`

| Qué | Comando |
|---|---|
| Generar tienda antes/después | `python store/build_store.py` |
| Verificación medida | `python scripts/verify.py` (usa el puerto 4310) → `verificacion/resultados.json` |
| Caso de estudio + informes | `python scripts/build_case.py` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Auditar un sitio | `python -m auditor.cli audit URL --config auditor/config_demo.json --out salida/a.json --shots salida` |
| Informe | `python -m auditor.cli report salida/a.json --out salida/informe --name "Cliente"` |
| Comparar (monitoreo) | `python -m auditor.cli compare vieja.json nueva.json` (código 1 = regresión) |
| Prospección | `python -m auditor.cli prospect urls.txt --lang es --out salida/prospectos` |
| Desplegar | `git push` a `main`: Vercel (proyecto `pp01-wcag-auditor`, Root Directory `site`) despliega solo desde GitHub `lopezyjeremy321-gif/pp01-auditor-accesibilidad` |

Rango de puertos de este proyecto: 4310–4319.

## Reglas
- Solo se audita la tienda demo, sitios propios o sitios con **autorización escrita**. La prospección visita únicamente la página de inicio, una vez, respetando robots.txt, sin enviar formularios.
- Nunca escribir "certificado", "garantizado" ni "ADA compliant guaranteed". Cada informe lleva la frase legal obligatoria.
- Nada de overlays.
- `data-seed` existe solo en la versión antes para medir la detección; los informes lo ocultan.
- Tokens en 3 capas en `assets/store.css` y `assets/case.css`; `tests/test_tokens.py` vigila contraste y que no haya hex crudo.
- Sin scripts en línea (CSP `script-src 'self'`, `style-src 'self'`).
- Tipografías locales OFL: Calistoga + Atkinson Hyperlegible (tienda), Syne + Atkinson + Space Mono (caso e informes).
- Las comprobaciones `jp-*` son heurísticas: cada hallazgo se confirma en la revisión manual antes de entregarlo a un cliente.
