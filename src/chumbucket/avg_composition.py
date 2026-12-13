
# avg_composition(zoo_df, start_year, end_year, species_name)

import pandas as pd
import numpy as np

def avg_composition(
    zoo_df: pd.DataFrame | None = None,
    year_start: int | None = None,
    year_end: int | None = None,
    species: str | list[str] | None = None, 
) -> pd.DataFrame:

    if year_start is not None and year_end is not None and year_start > year_end:
        raise ValueError("Invalid time range: years are out of order")

    required_zoo = {"Species_name", "AvgOfOrgPerL"}
    missing_zoo = required_zoo - set(zoo_df.columns)
    if missing_zoo:
        raise ValueError(f"zoo_df missing required columns: {sorted(missing_zoo)}")

    df = zoo_df.copy()
    df["AvgOfOrgPerL"] = pd.to_numeric(df["AvgOfOrgPerL"], errors="coerce")
    if "Year" in df.columns:
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df = df.dropna(subset=["Year", "AvgOfOrgPerL"])
    if "Year" in df.columns:
        df["Year"] = df["Year"].astype(int)

    if year_start is not None or year_end is not None:
        if "Year" not in df.columns:
            raise ValueError("A year range was given but the data has no 'Year' column")
        if year_start is not None:
            df = df[df["Year"] >= year_start]
        if year_end is not None:
            df = df[df["Year"] <= year_end]

    if species is not None:
        if isinstance(species, str):
            species = [species]
        df = df[df["Species_name"].isin(species)]

    return df.groupby("Species_name", as_index=False)["AvgOfOrgPerL"].mean()
    


