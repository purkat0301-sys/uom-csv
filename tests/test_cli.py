import json
from pathlib import Path
from uom_csv.cli import main

EX = Path(__file__).resolve().parents[1] / "examples"


def test_one():
    assert main(["one", "PCS"]) == 0
    assert main(["one", "furlong"]) == 1


def test_aliases_list(capsys):
    assert main(["aliases"]) == 0
    assert "KG:" in capsys.readouterr().out


def test_clean():
    assert main(["csv", str(EX / "lines-clean.csv")]) == 0


def test_messy(capsys):
    assert main(["csv", str(EX / "lines.csv"), "--format", "json"]) == 1
    data = json.loads(capsys.readouterr().out)
    assert data["summary"]["errors"] >= 1


def test_missing():
    assert main(["csv", "/no/lines.csv"]) == 2
