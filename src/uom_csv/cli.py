"""Command line for uom-csv."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .check import audit
from .units import GROUPS, canonical


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="uom-csv",
        description="Normalize unit-of-measure aliases and flag mixed or unknown UOMs.",
    )
    p.add_argument("--version", action="version", version=f"uom-csv {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("one", help="show the canonical form of one UOM")
    t.add_argument("value")
    s = sub.add_parser("csv", help="check a UOM column")
    s.add_argument("file")
    s.add_argument("--uom-col")
    s.add_argument("--sku-col")
    s.add_argument("--format", choices=("text", "json"), default="text")
    lst = sub.add_parser("aliases", help="print the built-in alias list")
    a = p.parse_args(argv)
    if a.cmd == "aliases":
        for canon in GROUPS:
            names = ", ".join(GROUPS[canon])
            print(f"{canon}: {names}")
        return 0
    if a.cmd == "one":
        can = canonical(a.value)
        if can is None:
            print(f"{a.value}: unknown")
            return 1
        print(f"{a.value}: {can}")
        return 0
    try:
        findings, summary = audit(Path(a.file), uom_col=a.uom_col, sku_col=a.sku_col)
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.format == "json":
        json.dump({"summary": summary, "findings": [f.__dict__ for f in findings]}, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        print(f"{summary['rows']} row(s), {summary['known']} known UOM(s): {summary['errors']} error(s)")
        for f in findings:
            print(f"  {f.line()}")
    return 1 if findings else 0
