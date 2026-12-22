# Money and Happiness

CS Fundamentals 2026 · Group Project 1 · Team 1 · Topic 4

Does life satisfaction rise as countries get richer? We examine how GDP per capita and life satisfaction change within countries over time and how life satisfaction differs across countries at different income levels.

## Research Questions

| Question | Approach |
| --- | --- |
| **Q1.** Do countries with higher GDP per capita tend to report higher life satisfaction? | Compare life satisfaction across four GDP quartiles using box plots. Calculate Spearman’s rank correlation across individual countries. |
| **Q2.** In what share of countries did GDP per capita rise while life satisfaction fell? | For each country with at least two years of data, fit a linear trend to each indicator. Count countries with a positive GDP slope and a negative life satisfaction slope. |
| **Q3.** How did GDP per capita and life satisfaction change around the COVID-19 pandemic? | Compare global and regional averages from 2015 to 2025, with a closer look at the change from 2019 to 2020. Each country with data in a given year has equal weight. |

These comparisons describe associations. They cannot establish whether changes in GDP cause changes in life satisfaction.

## Data

Both CSV files come from Our World in Data and are included in [data/](data/).

| Source | Local file | Measure |
| --- | --- | --- |
| [World Bank via Our World in Data](https://ourworldindata.org/grapher/gdp-per-capita-worldbank) | [gdp-per-capita-worldbank.csv](data/gdp-per-capita-worldbank.csv) | Annual GDP per capita adjusted for purchasing power, in constant 2021 international dollars. |
| [World Happiness Report via Our World in Data](https://ourworldindata.org/grapher/happiness-cantril-ladder) | [happiness-cantril-ladder.csv](data/happiness-cantril-ladder.csv) | Average self-reported life satisfaction on the Cantril ladder, from 0 (worst possible life) to 10 (best possible life). |

### Preparing the Data

[clean_data.py](clean_data.py) joins the files on `Entity` and `Year`, keeping only pairs present in both files. It separates rows using the `World region according to OWID` column.

- `merge_countries_mh.csv` contains one row per country or economy per year with a region label. All three analyses use this file.
- `merge_income_mh.csv` contains rows without a region label, including aggregate groups. The notebook excludes these rows from country comparisons.

**Why Q1 reads the original GDP file**

The 2025 life satisfaction score covers surveys from 2023 to 2025. Q1 averages GDP per capita over those same three years and keeps only countries with GDP data for all three. Reading the original file preserves GDP observations for years that have no matching survey entry.

## How to Run

1. With Git and Python 3 installed, run the following commands in a terminal.

   ```bash
   git clone https://github.com/NagitoSaito/cs2026-team1-topic4.git
   cd cs2026-team1-topic4
   python -m pip install jupyterlab pandas numpy "matplotlib>=3.9" scipy
   python -m jupyterlab notebook.ipynb
   ```

2. In [notebook.ipynb](notebook.ipynb), select the Python kernel for the environment used above.

3. Choose **Kernel → Restart Kernel and Run All Cells**. The first code cell runs `%run clean_data.py` automatically. Keep the repository root as the working directory so that relative paths resolve correctly.

The notebook displays the charts and statistics. It also saves the following figures.

| Analysis | Saved figures |
| --- | --- |
| Q1 | `output/q1/Q1_boxplot.png` |
| Q2 | `output/q2/Q2_economic_slowdown.png`, `Q2_quadrants.png` (saved in the repository root) |
| Q3 | `output/q3/` (time series and scatter plots for 2019, 2020 and 2021) |

## Analysis Modules

The tables list the functions called by the notebook. Plotting functions save PNG files and return `None`.

### Q1 · [q1_analysis.py](q1_analysis.py)

| Function | Input | Output |
| --- | --- | --- |
| `prepare_q1_data()` | Country data, original GDP data | Matched country records and the three GDP years |
| `summarize_by_gdp_group()` | Matched records | Adds quartile labels and returns group sizes, GDP ranges and median life satisfaction |
| `plot_boxplot()` | Grouped records, summary, years | Life satisfaction distributions by GDP quartile |
| `spearman_gdp_life()` | Matched records | Spearman’s rank correlation between average GDP per capita and life satisfaction |

### Q2 · [q2_analysis.py](q2_analysis.py)

| Function | Input | Output |
| --- | --- | --- |
| `calculate_percentage()` | Country data | Country trends and the percentage with rising GDP per capita and falling life satisfaction |
| `plot_quadrants()` | Country trends | Four quadrants showing the directions of both trends |
| `plot_economic_slowdown()` | Country data, trends | Percentage of countries with slowing GDP per capita growth in each comparison group |

### Q3 · [q3_analysis.py](q3_analysis.py)

| Function | Input | Output |
| --- | --- | --- |
| `plot_world_happiness()` | Country data | Global mean life satisfaction by year |
| `plot_world_gdp()` | Country data | Global mean GDP per capita by year |
| `plot_continent_happiness()` | Country data | Mean life satisfaction by region and year |
| `plot_continent_gdp()` | Country data | Mean GDP per capita by region and year |
| `plot_gdp_vs_happiness()` | Country data, year | Scatter plot with Spearman’s rank correlation |
| `report_stat()` | Country data | Prints global and regional percentage changes from 2019 to 2020 |
