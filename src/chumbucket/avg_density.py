
# avg_density(zoo_df, start_year, end_year, species_name)
#   function that creates a table with the average densities for Zooplankton species 
#   over a desired time range

# imports
import pandas as pd
import numpy as np

def avg_density(
    zoo_df: pd.DataFrame | None = None,
    year_start: int | None = None,
    year_end: int | None = None,
    species: str | list[str] | None = None, 
) -> pd.DataFrame:
    """
    Calculates average species densities over a desired time range

    Calculates the mean of the AvgOfOrgPerL values for each species over a range of time.
    A time range can be specified with a start year and an end year, and the function
    will calculate the mean AvgOfOrgPerL for each species in that given time range.
    If no time range is specified then the function will calculate the mean for each species
    over the entire time frame of the dataset. 
    Certain species can be specified, and the function will calculate the mean AvgOfOrgPerL
    for only those species.
    If no list of species is given then the function will calculate the mean for
    all of the species in the dataset.

    Args:
    zoo_df (pd.DataFrame): Zooplankton species foundational dataset.
    year_start (int, optional): First year in time range of interest. Defaults to None.
    year_end (int, optional): Last year in time range of interest. Defaults to None.
    species (str/list(str), optional): Zooplankton species of interest. Defaults to None.

    Returns:
    pd.DataFrame: A dataframe (table) with two columns: Species_name and AvgofOrgPerL.
    Species_name entries are all of the species specified by the input species list, 
    or all of the species in the dataset if no species are inputted.
    AvgofOrgPerL entries are the mean AvgofOrgPerL values for each species in the table
    over the time range inputted, or over the entire time range of the dataset if no 
    time range is inputted.
    
    Raises:
    ValueError: If the start year and end year of the time range are out of order.
    ValueError: If 'zoo_df' is missing required columns.
    """

    # check that start year and end year of time range are in order
    if year_start is not None and year_end is not None and year_start > year_end:
        raise ValueError("Invalid time range: years are out of order")

    # check that zoo_df has required columns for function to run
    required_zoo = {"Species_name", "AvgOfOrgPerL"}
    missing_zoo = required_zoo - set(zoo_df.columns)
    if missing_zoo:
        raise ValueError(f"zoo_df missing required columns: {sorted(missing_zoo)}")

    # edit zoo_df so it is organized by year
    df = zoo_df.copy()
    df["AvgOfOrgPerL"] = pd.to_numeric(df["AvgOfOrgPerL"], errors="coerce")
    if "Year" in df.columns:
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df = df.dropna(subset=["Year", "AvgOfOrgPerL"])
    if "Year" in df.columns:
        df["Year"] = df["Year"].astype(int)

    # filter to just the years of interest
    if year_start is not None or year_end is not None:
        if year_start is not None:
            df = df[df["Year"] >= year_start]
        if year_end is not None:
            df = df[df["Year"] <= year_end]

    # filter to just the species of interest
    if species is not None:
        if isinstance(species, str):
            species = [species]
        df = df[df["Species_name"].isin(species)]

    # calculate the mean over the time range for each species of interest
    return df.groupby("Species_name", as_index=False)["AvgOfOrgPerL"].mean()
    


