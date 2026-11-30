"""Unit-of-measure aliases to a short canonical form."""
from __future__ import annotations

# Canonical form -> accepted aliases (case-insensitive; spaces, dots and
# underscores are ignored). UNECE Rec. 20 common codes are included as
# aliases of the short form.
GROUPS: dict[str, tuple[str, ...]] = {
    "EA": ("ea", "each", "pcs", "pc", "piece", "pieces", "unit", "units", "pce", "pces"),
    "SET": ("set", "sets", "kit", "kits"),
    "PR": ("pr", "pair", "pairs", "npr"),
    "DZ": ("dz", "doz", "dozen", "dozens"),
    "KG": ("kg", "kgs", "kilo", "kilos", "kilogram", "kilograms", "kgm"),
    "G": ("g", "gram", "grams", "gm", "grm"),
    "LB": ("lb", "lbs", "pound", "pounds", "lbr"),
    "OZ": ("oz", "ounce", "ounces", "onz"),
    "T": ("t", "ton", "tons", "tonne", "tonnes", "mt", "tne"),
    "M": ("m", "meter", "meters", "metre", "metres", "mtr"),
    "CM": ("cm", "centimeter", "centimeters", "centimetre", "centimetres", "cmt"),
    "MM": ("mm", "millimeter", "millimeters", "millimetre", "millimetres", "mmt"),
    "IN": ("in", "inch", "inches", "inh"),
    "FT": ("ft", "foot", "feet", "fot"),
    "M2": ("m2", "sqm", "sq_m", "mtk"),
    "M3": ("m3", "cbm", "cu_m", "cubic_meter", "cubic_metre", "mtq"),
    "L": ("l", "liter", "litre", "liters", "litres", "ltr"),
    "ML": ("ml", "milliliter", "millilitre", "milliliters", "millilitres", "mlt"),
    "CTN": ("ctn", "carton", "cartons", "box", "boxes", "cs", "case", "cases"),
    "PK": ("pk", "pack", "packs", "pkg", "package", "packages"),
    "PAL": ("pal", "pallet", "pallets", "plt", "plts"),
    "ROL": ("rol", "roll", "rolls"),
}


def normalize_token(raw: str) -> str:
    return "".join(ch for ch in raw.strip().lower() if ch.isalnum())


ALIASES: dict[str, str] = {}
for _canon, _names in GROUPS.items():
    ALIASES[normalize_token(_canon)] = _canon
    for _n in _names:
        ALIASES[normalize_token(_n)] = _canon


def canonical(raw: str) -> str | None:
    token = normalize_token(raw)
    if token == "":
        return None
    return ALIASES.get(token)
