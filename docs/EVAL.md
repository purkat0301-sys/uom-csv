# How uom-csv was checked

Alias mapping is a table lookup. Consistency is a set of canonical forms per SKU.

- `canonical("PCS")` and `canonical("each")` are `EA`; `canonical("KGM")` is `KG`; `canonical("cbm")` is `M3`. A unit test requires those results. `canonical("furlong")` is unknown.
- `examples/lines-clean.csv` uses `PCS` and `ea` on the same SKU (both `EA`) and `KGM` on another. CI requires a clean report.
- `examples/lines.csv` mixes `PCS` and `KG` on `WIDGET-A`, has an unknown unit `furlong`, and an empty UOM. The unit tests require those three codes, and CI diffs the full output.

This is not a converter and not a test against a live warehouse list. The alias table is a practical subset, not the official UNECE Recommendation 20 catalogue.
