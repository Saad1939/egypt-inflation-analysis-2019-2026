# excel

[`egypt_cpi_analysis.xlsx`](egypt_cpi_analysis.xlsx) is the project's analysis workbook: the CAPMAS series, the division pivot, and the six questions the deck answers, in one file.

The plain export of the dataset stays at [`../data/cpi_egypt_2019_2026.xlsx`](../data/cpi_egypt_2019_2026.xlsx).

## Sheets

| Sheet | What it holds |
| :--- | :--- |
| **Egypt_CPI_Data** | 20,407 rows, one per series per month, 21 columns: region, level, division, sub-group, weight, index, monthly and annual change, cumulative change since January 2019, real value of 100 EGP, series source. |
| **Sheet1** | Pivot: average annual inflation by division, months across the columns (2019–2026). |
| **Q1** | Which divisions drove inflation between January 2020 and November 2026, ranked by contribution. Food adds 82.53 of the 195.81 index points gained since January 2020; housing adds 24.41. |
| **Q2** | How the headline index moved month by month. It rose from 98.42 in January 2019 to 301.03 in November 2026, a gain of 205.9%. |
| **Q3** | How annual inflation compared across urban, rural and total Egypt. Total inflation peaked at 35.3% in 2023 and averages 12.6% for 2026 to date. |
| **Q4** | What 100 EGP of January 2019 is worth today. 32.69 EGP in November 2026, from 100 at the start. |
| **Q5** | Which divisions are inflating fastest in November 2026, ranked. Housing 22.18% and education 20.05% lead, health 5.79% is lowest; six of the twelve divisions sit above the 14.1% headline. |
| **Q6** | Which food sub-groups are driving food inflation. Vegetables 40.51%, against milk, cheese and eggs 4.06% and sugar 3.10%. |

Every Q sheet carries the chart for its question below the table.

## Conventions

- **Weights** are fractions of the basket: 0.5034 means 50.34% of household spending. The twelve divisions sum to 1.0000.
- **Change columns** (`MoM_Inflation`, `YoY_Inflation`, `Cumul_Inflation_vs_Jan2019`) are fractions displayed as percentages: 0.1410 reads 14.10%.
- **Real_Value_100_EGP** = 100 × (index in January 2019 ÷ index now).
- **Q1 has two different contribution measures.** Column F (weight × growth × 100) shares out growth and sums to 188.11. Column G (weight × change in index) counts index points and sums to 195.81. The deck quotes the index points.
- **Q5's 14.23% grand total** is the unweighted average of the twelve divisions, not the headline. The headline weights each division by its share of spending, which is why it reads 14.1%.
- The rural postal services series starts in February 2019, so its cumulative and real-value columns are blank.

## Source

CAPMAS monthly CPI bulletins, base 2018/2019 = 100, January 2019 to November 2026 (95 months, 215 series).
