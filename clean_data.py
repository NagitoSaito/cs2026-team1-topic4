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
    gdp,
    happiness,
    on=["Entity", "Year"],
    how="inner",
    suffixes=("_GDP", "_Happiness")
)

bycountry = matching[matching["World region according to OWID"].notna()].copy()
byincome = matching[matching["World region according to OWID"].isna()].copy()

bycountry.to_csv("merge_countries_mh.csv", index=False)
byincome.to_csv("merge_income_mh.csv", index=False)
print(f"{len(bycountry)} data successfully saved as merge_countries_mh.csv")
print(f"{len(byincome)} data successfully saved as merge_income_mh.csv")
