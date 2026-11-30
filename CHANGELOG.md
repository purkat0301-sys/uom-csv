# Changelog

## 0.1.0 - 2026-12-01

- Map unit-of-measure aliases to a short canonical form and flag empty, unknown or mixed UOMs on a CSV.
- `uom-csv one` for a single token and `uom-csv aliases` for the built-in list. `--format json`.
- Zero runtime dependencies. Tests and example outputs are checked on Python 3.10-3.13. No quantity conversion.
