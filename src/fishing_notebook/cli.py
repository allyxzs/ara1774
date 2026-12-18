
import json
import sys
from .core import DEMO, analyze, grafico_svg, report_text
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print("usage: ara1774 <demo|weigh <file.json>|grafico [out.svg]|serve|--version>", file=sys.stderr)
        return 1
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1774 1.0.0")
    elif cmd == "demo":
        sys.stdout.write(report_text(analyze(DEMO)))
    elif cmd == "weigh":
        if len(args) < 2:
            print("usage: ara1774 weigh <file.json>", file=sys.stderr)
            return 1
        with open(args[1], encoding="utf-8") as fh:
            data = json.load(fh)
        sys.stdout.write(report_text(analyze(data)))
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
            print("wrote", args[1])
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print("unknown command", cmd, file=sys.stderr)
        return 1
    return 0
