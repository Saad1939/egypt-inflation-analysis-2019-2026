# python

[`inflation_analysis.py`](inflation_analysis.py) prints every number the deck quotes, worked out from the index and the weight alone. It does not read the workbook's pre-computed change, cumulative or real-value columns.

```bash
python3 python/inflation_analysis.py
```

It needs `openpyxl`, because the dataset ships as an `.xlsx` and there is no CSV in the repo:

```bash
pip install openpyxl
```

Nothing else is installed, and it takes no arguments.

## What it prints

- **The November 2026 headline block:** index 301.028, annual change 14.10%, monthly change 1.66%, cumulative since January 2019 205.86%, real value of 100 EGP 32.69.
- **Division contributions since January 2020, ranked.** Each one is weight × the change in that division's own index. Food is 82.53 of the 195.81 points.
- **The divisions above the headline:** six of twelve, with their annual change.
- **Food sub-groups, ranked:** vegetables 40.51% at the top, sugar 3.10% at the bottom.
- **Urban against rural:** annual change for each, and the count of months rural ran above urban.

## Two notes on method

- Contributions use the current month's weight and the change in the division's index since January 2020. That is why they add to 195.81 index points and not to the 14.1% headline: the headline is CAPMAS's own weighted aggregation, and weight × change only approximates it.
- The rural-versus-urban count compares annual change at one decimal place, the precision CAPMAS publishes, across the 83 months where both scopes have a year-earlier index in this file. The four months of late 2019 have no 2018 base in the export, which is why the count is out of 83 rather than 87.
