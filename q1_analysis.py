"""Q1: What is the relationship between GDP per capita and life satisfaction?

Latest-year life satisfaction is compared across four GDP per capita groups.
Life satisfaction in year T is a 3-year survey average (T-2 to T), so GDP per capita
is averaged over the same years using the raw GDP file.
"""

import os

import pandas as pd
import matplotlib.pyplot as plt

REGION_COL = "World region according to OWID"
GDP_COL = "GDP per capita"
LIFE_COL = "Self-reported life satisfaction"
GROUP_NAMES = ["Q1 (lowest GDP)", "Q2", "Q3", "Q4 (highest GDP)"]


def prepare_q1_data(countries, gdp_raw):
    """Return one row per country (latest-year life satisfaction, 3-year average GDP) and the GDP years."""
    latest_year = int(countries["Year"].max())
    years = [latest_year - 2, latest_year - 1, latest_year]

    life = countries.loc[countries["Year"] == latest_year, ["Entity", LIFE_COL]]
    life = life.rename(columns={LIFE_COL: "life_satisfaction"})

    # Countries only (aggregates have no region); keep countries with all 3 years
    gdp = gdp_raw[gdp_raw[REGION_COL].notna() & gdp_raw["Year"].isin(years)]
    gdp = gdp.groupby("Entity")[GDP_COL].agg(gdp_3yr_avg="mean", n_years="count").reset_index()
    gdp = gdp[gdp["n_years"] == len(years)]

    data = life.merge(gdp[["Entity", "gdp_3yr_avg"]], on="Entity", how="inner")
    print(f"Life satisfaction year: {latest_year} | GDP years: {years}")
    print(f"Countries with life satisfaction: {len(life)} | used: {len(data)}")
    print("Dropped (no 3-year GDP):", sorted(set(life["Entity"]) - set(data["Entity"])))
    return data, years


def summarize_by_gdp_group(data):
    """Add GDP quartile groups to data and return the summary table per group."""
    data["gdp_group"] = pd.qcut(data["gdp_3yr_avg"], 4, labels=GROUP_NAMES)
    return data.groupby("gdp_group", observed=True).agg(
        countries=("Entity", "count"),
        gdp_min=("gdp_3yr_avg", "min"),
        gdp_max=("gdp_3yr_avg", "max"),
        median_life_satisfaction=("life_satisfaction", "median"),
    ).round(2)


def spearman_gdp_life(data):
    """Spearman correlation between 3-year average GDP and life satisfaction."""
    return data["gdp_3yr_avg"].corr(data["life_satisfaction"], method="spearman")


def plot_boxplot(data, summary, years, output_path="output/q1/Q1_boxplot.png"):
    """Box plot of life satisfaction by GDP group; saves a PNG and shows the figure."""
    box_data = [data.loc[data["gdp_group"] == g, "life_satisfaction"] for g in GROUP_NAMES]
    tick_labels = [
        f"{g}\n${summary.loc[g, 'gdp_min'] / 1000:.0f}k–{summary.loc[g, 'gdp_max'] / 1000:.0f}k\n(n={summary.loc[g, 'countries']})"
        for g in GROUP_NAMES
    ]
    low, high = summary["median_life_satisfaction"].iloc[[0, -1]]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.boxplot(box_data, tick_labels=tick_labels, patch_artist=True,
               boxprops={"facecolor": "#9ecae1"}, medianprops={"color": "#08519c", "linewidth": 2})
    ax.set_ylim(0, 10)
    ax.set_xlabel(f"GDP per capita group (PPP, constant 2021 int-$, {years[0]}–{years[-1]} average)")
    ax.set_ylabel("Life satisfaction (0–10)")
    ax.set_title(f"Median life satisfaction rises from {low:.1f} to {high:.1f} across GDP groups ({years[-1]})")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)  # create output/q1/ if needed
    fig.savefig(output_path, dpi=200)
    plt.show()
