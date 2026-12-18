"""cli.py — demo | pace <file.json> [--json] | grafico [path] | serve."""
import json
import sys

from . import core
from .server import serve

USAGE = "usage: ara1834 demo | pace <file.json> [--json] | grafico [path] | serve | --version [--lang en|pt|es]"


def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    args, i = [], 0
    while i < len(raw):
        if raw[i] == "--lang":
            if i + 1 >= len(raw) or raw[i + 1] not in ("en", "pt", "es"):
                print("--lang must be en, pt or es", file=sys.stderr)
                return 2
            i += 2
            continue
        args.append(raw[i])
        i += 1
    if not args:
        print(USAGE, file=sys.stderr)
        return 2
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1834 1.0.0")
        return 0
    if cmd == "demo":
        sys.stdout.write(core.plan_text(core.demo_plan()))
        return 0
    if cmd == "pace":
        if len(args) < 2:
            print("usage: ara1834 pace <file.json> [--json]", file=sys.stderr)
            return 2
        try:
            with open(args[1], encoding="utf-8") as fh:
                result = core.plan(json.load(fh))
        except Exception as exc:
            print("error:", exc, file=sys.stderr)
            return 2
        if "--json" in args:
            print(json.dumps(result, ensure_ascii=False))
        else:
            sys.stdout.write(core.plan_text(result))
        return 0
    if cmd == "grafico":
        path = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(core.grafico(core.demo_plan()))
        print("wrote", path)
        return 0
    if cmd == "serve":
        serve()
        return 0
    print(USAGE, file=sys.stderr)
    return 2
