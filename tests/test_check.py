from pathlib import Path
from uom_csv.check import audit
from uom_csv.units import canonical

EX = Path(__file__).resolve().parents[1] / "examples"


def test_aliases():
    assert canonical("PCS") == "EA"
    assert canonical("each") == "EA"
    assert canonical("KGM") == "KG"
    assert canonical("cbm") == "M3"
    assert canonical("ltr") == "L"
    assert canonical("furlong") is None


def test_clean():
    findings, _ = audit(EX / "lines-clean.csv")
    assert findings == []


def test_messy():
    findings, _ = audit(EX / "lines.csv")
    codes = {f.code for f in findings}
    assert "mixed-uom" in codes
    assert "unknown-uom" in codes
    assert "empty-uom" in codes
    mixed = [f for f in findings if f.code == "mixed-uom"][0]
    assert mixed.sku == "WIDGET-A"
    assert "EA" in mixed.message and "KG" in mixed.message
