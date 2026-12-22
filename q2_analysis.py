import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def calculate_percentage(df):
    df = df.dropna(subset=["World region according to OWID"])

    df = df.rename(columns={
        "GDP per capita": "GDP",
        "Self-reported life satisfaction": "Happiness",
        "World region according to OWID": "Region"
    })

    df = df[["Entity", "Year", "GDP", "Happiness", "Region"]]

    print(df.head())
    print(df.shape)
    print(df["Entity"].nunique())

    # %%
    results = []

    for country, group in df.groupby("Entity"):

        if group["Year"].nunique() < 2:
            continue

        gdp_slope = np.polyfit(group["Year"], group["GDP"], 1)[0]

        happiness_slope = np.polyfit(group["Year"], group["Happiness"], 1)[0]

        results.append({
            "Country": country,
            "Region": group["Region"].iloc[0],
            "GDP_slope": gdp_slope,
            "Happiness_slope": happiness_slope
        })

    trends = pd.DataFrame(results)

    print(trends.head(10))
    print(trends.shape)

    # %%
    target = trends[
        (trends["GDP_slope"] > 0) &
        (trends["Happiness_slope"] < 0)
    ]

    print(target)

    total_countries = len(trends)
    target_countries = len(target)

    percentage = target_countries / total_countries * 100

    print("Total countries:", total_countries)
    print("Target countries:", target_countries)
    print(f"Percentage: {percentage:.2f}%")
    return trends, percentage

# %%
def plot_economic_slowdown(df, trends):

    df = df.rename(columns={
        "GDP per capita": "GDP",
        "Self-reported life satisfaction": "Happiness",
        "World region according to OWID": "Region"
    })
    df = df.sort_values(["Entity", "Year"])

    df["Year_gap"] = df.groupby("Entity")["Year"].diff()

    df["GDP_growth"] = (
        (df["GDP"] / df.groupby("Entity")["GDP"].shift(1))
        ** (1 / df["Year_gap"]) - 1
    ) * 100

    print(df.head(15))

    # %%
    growth_results = []

    for country, group in df.groupby("Entity"):

        group = group.dropna(subset=["GDP_growth"])

        if len(group) < 2:
            continue

        growth_slope = np.polyfit(
            group["Year"], group["GDP_growth"], 1
        )[0]

        growth_results.append({
            "Country": country,
            "Growth_slope": growth_slope
        })

    growth_trends = pd.DataFrame(growth_results)

    print(growth_trends.head(10))
    print(growth_trends.shape)

    # %%
    analysis = pd.merge(
        trends,
        growth_trends,
        on="Country",
        how="inner"
    )

    print(analysis.head(10))
    print(analysis.shape)
    print(analysis.isna().sum())

    # %%
    all_countries = analysis

    happy_up = analysis[
        (analysis["GDP_slope"] > 0) &
        (analysis["Happiness_slope"] > 0)
    ]

    happy_down = analysis[
        (analysis["GDP_slope"] > 0) &
        (analysis["Happiness_slope"] < 0)
    ]

    p1 = (all_countries["Growth_slope"] < 0).mean() * 100
    p2 = (happy_up["Growth_slope"] < 0).mean() * 100
    p3 = (happy_down["Growth_slope"] < 0).mean() * 100

    print(f"All countries: {p1:.2f}%")
    print(f"GDP ↑ Happiness ↑: {p2:.2f}%")
    print(f"GDP ↑ Happiness ↓: {p3:.2f}%")

    labels = [
    "All countries",
    "GDP per capita ↑\nHappiness ↑",
    "GDP per capita ↑\nHappiness ↓"
    ]

    values = [p1, p2, p3]

    colors = ["#8FA3B8", "#38769B", "#E85B16"]

    fig, ax = plt.subplots(figsize=(9, 6))

    bars = ax.bar(labels, values, color=colors, width=0.6)

    ax.bar_label(bars, fmt="%.2f%%", padding=5, fontsize=13)

    ax.set_title(
        "Declining GDP per Capita Growth Rates Across Groups",
        fontsize=15,
        pad=20
    )

    ax.set_ylabel("Countries with declining GDP per capita growth rates (%)")

    ax.set_ylim(0, 80)

    ax.grid(axis="y", linestyle="--", alpha=0.3)
    output_dir = Path("output/q2")
    output_dir.mkdir(parents = True, exist_ok = True)

    plt.tight_layout()
    plt.savefig(f"{output_dir}/Q2_economic_slowdown.png", dpi=300)
    plt.show()

# %%
def plot_quadrants(trends):

    total_countries = len(trends)

    target = trends[
        (trends["GDP_slope"] > 0) &
        (trends["Happiness_slope"] < 0)
    ]

    target_countries = len(target)
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.set_xscale("asinh", linear_width=300)
    ax.set_xticks([-8000, -2000, -500, 0, 500, 2000, 8000])
    ax.xaxis.set_major_formatter("{x:,.0f}")
    ax.set_ylim(-0.26, 0.21)

    ax.axhline(0, color="gray", lw=1)
    ax.axvline(0, color="gray", lw=1)

    other = trends[~trends["Country"].isin(target["Country"])]


    ax.scatter(
        other["GDP_slope"],
        other["Happiness_slope"],
        color="#38769B",
        s=52,
        edgecolors="white",
        linewidths=0.6
    )

    ax.scatter(
        target["GDP_slope"],
        target["Happiness_slope"],
        color="#E85B16",
        s=52,
        edgecolors="white",
        linewidths=0.6
    )

    ax.set_title(
        f"GDP per capita rose while life satisfaction fell in {len(target)} of {len(trends)} economies",
        fontsize=15,
        pad=18
    )

    ax.set_xlabel("Annual change in GDP per capita (constant 2021 international $)")
    ax.set_ylabel("Annual change in life satisfaction (points)")

    ax.text(0.04, 0.93, "GDP down, satisfaction up",
            transform=ax.transAxes)

    ax.text(0.70, 0.93, "Both up",
            transform=ax.transAxes)

    ax.text(0.10, 0.04, "Both down",
            transform=ax.transAxes)

    ax.text(0.56, 0.04, "GDP up, satisfaction down",
            transform=ax.transAxes,
            color="#BF4411", weight="bold")

    fig.tight_layout()
    output_dir = Path("output/q2")
    output_dir.mkdir(parents = True, exist_ok = True)
    
    plt.savefig(f"{output_dir}/Q2_quadrants.png", dpi=200)
    plt.show()

# %%



