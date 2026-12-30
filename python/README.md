# python

[`inflation_analysis.py`](inflation_analysis.py) prints every number the deck quotes, worked out from the index and the weight alone. It does not read the workbook's pre-computed change, cumulative or real-value columns.

```bash
pip install -r requirements.txt
python3 python/inflation_analysis.py
```

`openpyxl` is the only dependency, because the dataset ships as an `.xlsx` and there is no CSV in the repo. It is listed in [`requirements.txt`](../requirements.txt) at the repo root.

By default the script reads `data/cpi_egypt_2019_2026.xlsx`. Point it at another workbook with `--data`:

```bash
python3 python/inflation_analysis.py --data ~/Book1.xlsx
```

Columns are read by header name, not position, so a reordered sheet still works. Weights are accepted either as fractions (0.5034) or as percentages (50.34), and the date column as a real date or a text month, which is why the same script runs on both of the project's workbook layouts.

## What it prints

- **The November 2026 headline block:** index 301.028, annual change 14.10%, monthly change 1.66%, cumulative since January 2019 205.86%, real value of 100 EGP 32.69.
- **Division contributions since January 2020, ranked.** Each one is weight × the change in that division's own index. Food is 82.53 of the 195.81 points.
- **A current-year contribution column** beside it: weight × annual change × 100, in percentage points. Those twelve add to 14.50 pp.
- **The divisions above the headline:** six of twelve, with their annual change.
- **Food sub-groups, ranked:** vegetables 40.51% at the top, sugar 3.10% at the bottom.
- **Urban against rural:** annual change for each, and the count of months rural ran above urban.

## Two notes on method

- The 195.81 index points use the current month's weight and the change in each division's index since January 2020. The 14.50 pp column is a different measure: it is this month's annual change, weighted. Neither is the 14.1% headline, which is CAPMAS's own weighted aggregation.
- The rural-versus-urban count compares annual change at one decimal place, the precision CAPMAS publishes, across the 83 months where both scopes have a year-earlier index in this file. The four months of late 2019 have no 2018 base in the export, which is why the count is out of 83 rather than 87.
