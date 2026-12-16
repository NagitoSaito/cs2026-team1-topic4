import pandas as pd

gdp = pd.read_csv("data/gdp-per-capita-worldbank.csv")
happiness = pd.read_csv("data/happiness-cantril-ladder.csv")

print("GDP:", len(gdp))
print("Happiness:", len(happiness))

print("GDP missing values:")
print(gdp.isna().sum())

print("\nHappiness missing values:")
print(happiness.isna().sum())

matching = pd.merge(
    gdp[["Entity", "Year"]],
    happiness[["Entity", "Year"]],
    on=["Entity", "Year"],
    how="inner"
)

matching.to_csv("matching_country_years.csv", index=False)
print(f"{len(matching)} data successfully saved as gdp_happiness_merged.csv")
