> **Need to see whether a packing list mixes "PCS", "ea" and "KG" on the same SKU, or uses a unit you do not recognise? Start here.**
> uom-csv maps unit-of-measure aliases to a short canonical form and flags empty, unknown or mixed UOMs. It does not convert quantities.

<div align="center">

# uom-csv

**Are the units of measure on this CSV consistent, and are the aliases ones you know?**

[![CI](https://github.com/purkat0301-sys/uom-csv/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/uom-csv/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/messy.svg" alt="uom-csv reporting a mixed UOM on one SKU, an unknown unit and an empty UOM cell" width="900">

<sub>Real output on the fictional file in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

A packing or invoice CSV often writes `PCS`, `ea`, `KGM` and `boxes` in the same column. Some of those are the same unit under another name; some are not. uom-csv is a local alias and consistency check. It will not turn 1,000 g into 1 kg.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/uom-csv

uom-csv csv lines.csv
uom-csv one PCS
uom-csv aliases
```

Default columns (with aliases): `uom` / `unit` / `unit_of_measure`, optional `sku` / `item` (used to group mixed units).

## What it checks

| Code | Meaning |
|---|---|
| `unknown-uom` | The cell is not in the built-in alias list |
| `empty-uom` | The UOM cell is empty |
| `mixed-uom` | The same SKU uses more than one canonical UOM (for example `EA` and `KG`) |

`uom-csv one PCS` prints `PCS: EA`. `uom-csv aliases` prints the list. Common UNECE Recommendation 20 codes such as `PCE`, `KGM`, `MTR`, `MTQ` and `LTR` are accepted as aliases of the short form.

Exit codes: `0` clean (or a known alias for `one`), `1` findings (or an unknown alias for `one`), `2` usage or read error.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/uom-csv
- run: uom-csv csv lines.csv
```

## Limitations

- This is not a unit converter. Quantities are not rescaled in 0.1.0.
- The alias list is a practical subset, not the full UNECE Rec. 20 table, and it is not a legal packing-unit list for any one carrier.
- Mixed UOM is reported per SKU. Two genuine pack sizes of the same SKU (each and carton) will be flagged; that may be what you want to see.
- Tested on made-up files, not on a live WMS extract.

## Compared with other options

A GitHub search on 2026-12-01 found several CSV *unit conversion* tools. uom-csv does not convert; it normalises aliases and flags inconsistency. Related: [pack-csv](https://github.com/purkat0301-sys/pack-csv), [lot-csv](https://github.com/purkat0301-sys/lot-csv), [dim-csv](https://github.com/purkat0301-sys/dim-csv).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
