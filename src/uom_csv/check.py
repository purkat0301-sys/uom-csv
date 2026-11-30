"""UOM alias check and per-SKU consistency."""
from __future__ import annotations

import csv
import io
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from .units import canonical

ALIASES = {
    "sku": ("sku", "item", "item_code", "product", "part", "part_no"),
    "uom": ("uom", "unit", "unit_of_measure", "units", "uom_code", "qty_uom"),
}


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    sku: str
    message: str

    def line(self) -> str:
        who = self.sku or "list"
        return f"{who}: {self.level}: {self.code}: {self.message}"


def _open(path: Path) -> io.StringIO:
    data = path.read_bytes()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return io.StringIO(data.decode("utf-16"))
    return io.StringIO(data.decode("utf-8-sig"))


def _col(headers: list[str], aliases: tuple[str, ...], explicit: str | None = None) -> str | None:
    lower = {h.lower().strip().replace(" ", "_"): h for h in headers}
    if explicit:
        key = explicit.lower().replace(" ", "_")
        return lower.get(key) if explicit not in headers else explicit
    for a in aliases:
        if a in lower:
            return lower[a]
    return None


def audit(path: Path, *, uom_col: str | None = None, sku_col: str | None = None) -> tuple[list[Finding], dict]:
    with _open(path) as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError(f"{path}: no header row")
        headers = list(reader.fieldnames)
        c_sku = _col(headers, ALIASES["sku"], sku_col)
        c_uom = _col(headers, ALIASES["uom"], uom_col)
        if c_uom is None:
            raise ValueError(f"{path}: no UOM column (use --uom-col)")
        findings: list[Finding] = []
        by_sku: dict[str, set[str]] = defaultdict(set)
        rows = 0
        known = 0
        for i, rec in enumerate(reader, start=1):
            sku = ((rec.get(c_sku) or "").strip() if c_sku else "") or f"row {i}"
            raw = (rec.get(c_uom) or "").strip()
            rows += 1
            if raw == "":
                findings.append(Finding("error", "empty-uom", sku, f"row {i}: UOM is empty"))
                continue
            can = canonical(raw)
            if can is None:
                findings.append(Finding("error", "unknown-uom", sku, f"row {i}: {raw!r} is not in the alias list"))
                continue
            known += 1
            by_sku[sku].add(can)
        for sku, units in by_sku.items():
            if len(units) > 1:
                findings.append(
                    Finding("error", "mixed-uom", sku, f"several canonical UOMs on this SKU: {', '.join(sorted(units))}")
                )
        summary = {
            "rows": rows,
            "known": known,
            "errors": sum(1 for f in findings if f.level == "error"),
            "warnings": sum(1 for f in findings if f.level == "warning"),
        }
        return findings, summary
