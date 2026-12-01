"""CLI del auditor.
  python -m auditor.cli audit URL_BASE --config auditor/config_demo.json --out salida/auditoria.json [--shots salida]
  python -m auditor.cli report salida/auditoria.json --out salida/informe --name "Mi tienda"
  python -m auditor.cli compare anterior.json nueva.json        (sale con código 1 si hay regresiones)
  python -m auditor.cli prospect urls.txt --lang es --out salida/prospectos
Solo para la tienda demo, sitios propios o con autorización escrita (prospect: solo la página de inicio, una vez)."""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

from .engine import audit_site, flatten

ROOT = Path(__file__).resolve().parent.parent


def main(argv=None):
    ap = argparse.ArgumentParser(prog="auditor")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit")
    a.add_argument("base_url")
    a.add_argument("--config", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--shots")
    r = sub.add_parser("report")
    r.add_argument("audit_json")
    r.add_argument("--out", required=True)
    r.add_argument("--name", default="Website")
    c = sub.add_parser("compare")
    c.add_argument("old")
    c.add_argument("new")
    p = sub.add_parser("prospect")
    p.add_argument("urls_file")
    p.add_argument("--lang", choices=["en", "es"], default="en")
    p.add_argument("--out", required=True)
    p.add_argument("--cal", default="https://cal.com/viralclip-studio/15min")
    args = ap.parse_args(argv)

    if args.cmd == "audit":
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        res = audit_site(args.base_url, cfg, Path(args.shots) if args.shots else None)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        n = sum(len(f["nodes"]) for p_ in res["pages"] for f in p_["findings"])
        print(f"ok: {n} instancias en {len(res['pages'])} páginas -> {args.out}")
    elif args.cmd == "report":
        from .report import write_reports
        import shutil
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / "assets" / "case.css", out / "case.css")
        shutil.copy(ROOT / "assets" / "site.js", out / "site.js")
        if not (out / "fonts").exists():
            shutil.copytree(ROOT / "assets" / "fonts", out / "fonts")
        files = write_reports(json.loads(Path(args.audit_json).read_text(encoding="utf-8")), out, args.name, rel="")
        print("ok:", *map(str, files), sep="\n  ")
    elif args.cmd == "compare":
        old = set(map(tuple, flatten(json.loads(Path(args.old).read_text(encoding="utf-8")))))
        new = set(map(tuple, flatten(json.loads(Path(args.new).read_text(encoding="utf-8")))))
        added, fixed = sorted(new - old), sorted(old - new)
        print(json.dumps({"regressions": added, "fixed": fixed}, ensure_ascii=False, indent=1))
        return 1 if added else 0
    elif args.cmd == "prospect":
        from .prospect import prospect
        urls = [u.strip() for u in Path(args.urls_file).read_text(encoding="utf-8").splitlines() if u.strip() and not u.startswith("#")]
        res = prospect(urls, args.lang, Path(args.out), ROOT / "assets" / "case.css", args.cal, date.today().isoformat())
        print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
