"""
The numbers behind the Egypt CPI 2019-2026 deck.

Reads the CAPMAS series from data/cpi_egypt_2019_2026.xlsx and works
everything out from two columns: the index and the weight. Nothing is
taken from the workbook's pre-computed columns.

    python3 python/inflation_analysis.py
"""

from collections import defaultdict
from pathlib import Path

import openpyxl

DATA = Path(__file__).resolve().parent.parent / "data" / "cpi_egypt_2019_2026.xlsx"
HEADLINE = ("Headline", "All Items", "All Items")


def load():
    """{(region, level, division, item): [(month, weight, index), ...]} oldest first."""
    sheet = openpyxl.load_workbook(DATA, read_only=True)["Egypt_CPI_Data"]
    series = defaultdict(list)
    for row in sheet.iter_rows(min_row=2, values_only=True):
        series[(row[6], row[8], row[10], row[12])].append((row[1], row[14] / 100, row[15]))
    for points in series.values():
        points.sort()
    return series


def by_month(points):
    return {month: (weight, index) for month, weight, index in points}


def year_before(month):
    """'2026-11' -> '2025-11'."""
    return f"{int(month[:4]) - 1}{month[4:]}"


def annual_change(data, month):
    return data[month][1] / data[year_before(month)][1] - 1


def pct(value):
    return f"{value * 100:.2f}%"


def main():
    series = load()
    total = by_month(series[("Total",) + HEADLINE])
    months = sorted(total)
    now, start = months[-1], months[0]

    index_now, index_start = total[now][1], total[start][1]

    print(f"EGYPT CPI - {now}")
    print(f"Headline index            {index_now:,.3f}")
    print(f"Annual change (YoY)       {pct(annual_change(total, now))}")
    print(f"Monthly change (MoM)      {pct(index_now / total[months[-2]][1] - 1)}")
    print(f"Cumulative since Jan 2019 {pct(index_now / index_start - 1)}")
    print(f"Real value of 100 EGP     {100 * index_start / index_now:.2f}")
    print()

    # A division's contribution is its weight times the change in its own index.
    divisions = []
    for (region, level, division, _), points in series.items():
        if (region, level) != ("Total", "Division"):
            continue
        data = by_month(points)
        if "2020-01" in data and now in data:
            weight, index = data[now]
            divisions.append((division, weight * (index - data["2020-01"][1]), annual_change(data, now)))
    divisions.sort(key=lambda row: -row[1])

    points_total = sum(row[1] for row in divisions)
    print(f"DIVISIONS - INDEX POINTS ADDED SINCE JANUARY 2020 (total {points_total:.2f})")
    for name, points, change in divisions:
        print(f"{name:<56} {points:>6.2f}   annual {pct(change)}")
    print()

    headline_change = annual_change(total, now)
    above = [row for row in divisions if row[2] > headline_change]
    print(f"DIVISIONS ABOVE THE {pct(headline_change)} HEADLINE: {len(above)} of {len(divisions)}")
    print(", ".join(f"{name} {pct(change)}" for name, _, change in above))
    print()

    food = []
    for (region, level, division, item), points in series.items():
        if (region, level, division) != ("Total", "Sub-group", "Food and Non-Alcoholic Beverages"):
            continue
        data = by_month(points)
        if now in data and year_before(now) in data:
            food.append((item, annual_change(data, now)))
    food.sort(key=lambda row: -row[1])
    print("FOOD SUB-GROUPS - ANNUAL CHANGE")
    for name, change in food:
        print(f"{name:<56} {pct(change)}")
    print()

    print("URBAN VS RURAL - ANNUAL CHANGE")
    scopes = {region: by_month(series[(region,) + HEADLINE]) for region in ("Urban", "Rural", "Total")}
    for region, data in scopes.items():
        print(f"{region:<6} {pct(annual_change(data, now))}")
    shared = [
        month
        for month in sorted(set(scopes["Urban"]) & set(scopes["Rural"]))
        if year_before(month) in scopes["Urban"] and year_before(month) in scopes["Rural"]
    ]
    # Compare at one decimal place, the precision CAPMAS publishes.
    rural_ahead = sum(
        1 for month in shared
        if round(annual_change(scopes["Rural"], month), 3) > round(annual_change(scopes["Urban"], month), 3)
    )
    print(f"Rural was above urban in {rural_ahead} of the {len(shared)} months both have a year-earlier base.")


if __name__ == "__main__":
    main()
