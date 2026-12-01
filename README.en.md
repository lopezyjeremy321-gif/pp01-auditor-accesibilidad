# WCAG 2.2 AA Auditor (PP01) · 40 barriers seeded, 40 found, 0 left

**Problem.** UsableNet counted 5,114 digital accessibility lawsuits in the US in 2025, most against companies under $25M in revenue. The European Accessibility Act applies to B2C online stores since June 2025. Overlays do not fix this: the FTC fined accessiBe $1M in 2025.

**Client persona.** A Shopify store owner in Florida who just received a demand letter and needs to know what is broken, what to fix first and how to prove progress.

Live: https://pp01-wcag-auditor.vercel.app · broken store `/antes/` · fixed store `/despues/` · reports `/informe/`

## Measured results (`verificacion/resultados.json`)
| Metric | Value |
|---|---|
| Seeded barriers detected | 40 / 40 |
| Automated findings on the fixed store | 0 |
| Keyboard-only purchase on the fixed store | passes |
| Issue types / instances on the broken store | 33 / 193 |
| Lighthouse accessibility (case, store, report) | 100 / 100 / 100 |

I seeded the barriers and wrote the detector, so this is a best case. Every real audit adds a 12-point manual checklist (keyboard, NVDA/VoiceOver, zoom, reflow).

## Run
```
pip install -r requirements.txt && python -m playwright install chromium
python store/build_store.py
python scripts/verify.py
python scripts/build_case.py
python -m unittest discover -s tests -t .
```

**Legal notice.** This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance.

Author: Jeremy López · Jeiperd Solutions · Español: [README.md](README.md) · MIT License
