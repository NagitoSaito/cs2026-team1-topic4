
"""
COVID-19 Impact Analysis: GDP and Happiness (2015-2025)

Input columns:
    Entity
    Year
    GDP per capita
    World region according to OWID
    Self-reported life satisfaction

Functions:
    1. plot_world_happiness()
    2. plot_world_gdp()
    3. plot_continent_happiness()
    4. plot_continent_gdp()
    5. plot_gdp_vs_happiness()

Install dependencies:
    pip install pandas matplotlib
"""

import os
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# Configuration
# ============================================================

YEAR_START = 2015
YEAR_END = 2025

COVID_START = 2019
COVID_END = 2020

HAPPINESS_COL = "Self-reported life satisfaction"
GDP_COL = "GDP per capita"
REGION_COL = "World region according to OWID"

REGION_COLORS = {
    "Africa": "#E69F00",
    "Asia": "#56B4E9",
    "Europe": "#009E73",
    "North America": "#D55E00",
    "South America": "#CC79A7",
    "Oceania": "#0072B2"
}


# ============================================================
# Helper functions
# ============================================================

def validate_dataframe(df):
    """
    Check whether the input DataFrame contains
    all required columns.
    """

    required_columns = [
        "Entity",
        "Year",
        GDP_COL,
        HAPPINESS_COL,
        REGION_COL
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def prepare_data(df):
    """
    Prepare a copy of the DataFrame.

    Convert numerical columns to numeric types
    and restrict observations to 2015-2025.
    """

    validate_dataframe(df)

    data = df.copy()

    data["Year"] = pd.to_numeric(
        data["Year"], errors="coerce"
    )

    data[GDP_COL] = pd.to_numeric(
        data[GDP_COL], errors="coerce"
    )

    data[HAPPINESS_COL] = pd.to_numeric(
        data[HAPPINESS_COL], errors="coerce"
    )

    data = data[
        (data["Year"] >= YEAR_START) &
        (data["Year"] <= YEAR_END)
    ].copy()

    data["Year"] = data["Year"].astype(int)

    return data


def save_plot(fig, output_path):
    """
    Save the figure to the specified path.
    Create the output directory if necessary.
    """

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"Graph saved: {output_path}")

    plt.close(fig)


def highlight_covid_period(ax):
    """
    Highlight the period 2019-2020 in red.
    """

    ax.axvspan(
        COVID_START,
        COVID_END,
        color="red",
        alpha=0.15,
        label="COVID-19 period (2019-2020)"
    )


def format_year_axis(ax):
    """
    Set x-axis to display every year from 2015 to 2025.
    """

    ax.set_xlim(YEAR_START, YEAR_END)

    ax.set_xticks(
        range(YEAR_START, YEAR_END + 1)
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.4
    )


# ============================================================
# 1. Worldwide Happiness Trend
# ============================================================

def plot_world_happiness(
    df,
    output_path="covid_output/world_happiness.png"
):
    data = prepare_data(df)

    # Calculate worldwide average happiness by year
    yearly_data = (
        data.groupby("Year")[HAPPINESS_COL]
        .mean()
        .reindex(range(YEAR_START, YEAR_END + 1))
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        yearly_data.index,
        yearly_data.values,
        marker="o",
        linewidth=2.5,
        markersize=7,
        color="royalblue",
        label="Worldwide average happiness"
    )

    highlight_covid_period(ax)
    format_year_axis(ax)

    ax.set_title(
        "Worldwide Average Life Satisfaction (2015-2025)",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Average Life Satisfaction Score", fontsize=12)

    ax.legend(loc="best")

    save_plot(fig, output_path)


# ============================================================
# 2. Worldwide GDP Trend
# ============================================================

def plot_world_gdp(
    df,
    output_path="covid_output/world_gdp.png"
):
    data = prepare_data(df)

    # Calculate worldwide average GDP by year
    yearly_data = (
        data.groupby("Year")[GDP_COL]
        .mean()
        .reindex(range(YEAR_START, YEAR_END + 1))
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        yearly_data.index,
        yearly_data.values,
        marker="o",
        linewidth=2.5,
        markersize=7,
        color="darkgreen",
        label="Worldwide average GDP per capita"
    )

    highlight_covid_period(ax)
    format_year_axis(ax)

    ax.set_title(
        "Worldwide Average GDP per Capita (2015-2025)",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Average GDP per Capita", fontsize=12)

    ax.legend(loc="best")

    save_plot(fig, output_path)


# ============================================================
# 3. Happiness Trend by Continent
# ============================================================

def plot_continent_happiness(
    df,
    output_path="covid_output/continent_happiness.png"
):
    data = prepare_data(df)

    # Calculate regional average happiness
    regional_data = (
        data.groupby(["Year", REGION_COL])[HAPPINESS_COL]
        .mean()
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(13, 7))

    for region in sorted(regional_data[REGION_COL].dropna().unique()):

        region_data = regional_data[
            regional_data[REGION_COL] == region
        ].set_index("Year")

        region_data = region_data.reindex(
            range(YEAR_START, YEAR_END + 1)
        )

        color = REGION_COLORS.get(region, None)

        ax.plot(
            region_data.index,
            region_data[HAPPINESS_COL],
            marker="o",
            linewidth=2,
            markersize=5,
            color=color,
            label=region
        )

    highlight_covid_period(ax)
    format_year_axis(ax)

    ax.set_title(
        "Average Life Satisfaction by Continent (2015-2025)",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Average Life Satisfaction Score", fontsize=12)

    ax.legend(
        title="Continent",
        loc="best"
    )

    save_plot(fig, output_path)


# ============================================================
# 4. GDP Trend by Continent
# ============================================================

def plot_continent_gdp(
    df,
    output_path="covid_output/continent_gdp.png"
):
    data = prepare_data(df)

    # Calculate regional average GDP
    regional_data = (
        data.groupby(["Year", REGION_COL])[GDP_COL]
        .mean()
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(13, 7))

    for region in sorted(regional_data[REGION_COL].dropna().unique()):

        region_data = regional_data[
            regional_data[REGION_COL] == region
        ].set_index("Year")

        region_data = region_data.reindex(
            range(YEAR_START, YEAR_END + 1)
        )

        color = REGION_COLORS.get(region, None)

        ax.plot(
            region_data.index,
            region_data[GDP_COL],
            marker="o",
            linewidth=2,
            markersize=5,
            color=color,
            label=region
        )

    highlight_covid_period(ax)
    format_year_axis(ax)

    ax.set_title(
        "Average GDP per Capita by Continent (2015-2025)",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Average GDP per Capita", fontsize=12)

    ax.legend(
        title="Continent",
        loc="best"
    )

    save_plot(fig, output_path)


# ============================================================
# 5. GDP vs Happiness Scatter Plot
# ============================================================

def plot_gdp_vs_happiness(
    df,
    year,
    output_path=None
):

    data = prepare_data(df)

    if year < YEAR_START or year > YEAR_END:
        raise ValueError(
            f"Year must be between {YEAR_START} and {YEAR_END}."
        )

    # Filter data for the selected year
    year_data = data[
        data["Year"] == year
    ].dropna(
        subset=[GDP_COL, HAPPINESS_COL, REGION_COL]
    ).copy()

    if year_data.empty:
        raise ValueError(
            f"No valid observations available for {year}."
        )

    fig, ax = plt.subplots(figsize=(12, 8))

    # Plot each continent separately
    for region in sorted(year_data[REGION_COL].unique()):

        region_data = year_data[
            year_data[REGION_COL] == region
        ]

        color = REGION_COLORS.get(region, None)

        ax.scatter(
            region_data[HAPPINESS_COL],
            region_data[GDP_COL],
            color=color,
            label=region,
            alpha=0.75,
            s=65,
            edgecolors="black",
            linewidths=0.4
        )

    ax.set_title(
        f"GDP per Capita vs Life Satisfaction ({year})",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel(
        "Life Satisfaction Score",
        fontsize=12
    )

    ax.set_ylabel(
        "GDP per Capita",
        fontsize=12
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.4
    )

    ax.legend(
        title="Continent",
        loc="best"
    )

    if output_path is None:
        output_path = f"covid_output/gdp_vs_happiness_{year}.png"

    save_plot(fig, output_path)