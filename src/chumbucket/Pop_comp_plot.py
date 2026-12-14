"""
This function caluclates zooplankton species compositons and plotsspecies composition (y-axis) across time (x-axis).
    
    This will calculate the yearly % of population of each zooplankton species,
    then constructs a time series that is plotted showing zooplankton population
    composition over time.
    
    Inputs: zoo_df, zooplankton species data, species_name,
            agg, aggregation function (mean, median, or max)
            lifestage, optional zooplankton filter
    Outputs: plot, species_composition
"""

# imports
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def pop_comp_plot(
    zoo_df: pd.DataFrame,
    year_start: int,
    year_end: int,
) -> tuple[plt.Figure, plt.Axes, pd.DataFrame]:

    # first, double check that our zooplankton function has the required 
    required_zoo = {"Year", "datetime", "Species_name", "AvgOfOrgPerL"}
    missing_zoo = required_zoo - set(zoo_df.columns)
    if missing_zoo:
        raise ValueError(f"zoo_df missing required columns: {sorted(missing_zoo)}")
  
    df = zoo_df.copy()

    df["Species"] = df["Species_name"].str.strip().str.replace(r"\s+", " ", regex=True) #clean species names
    df["AvgOfOrgPerL"] = pd.to_numeric(df["AvgOfOrgPerL"], errors="coerce") #set abundance as numeric values
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce") #make sure years are numeric
    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

    #Check that year range is valid
    if year_start >= year_end:
        raise ValueError ("Invalid year range. year_start must be less than year_end")

    if year_start > df["Year"].max() or year_end < df["Year"].min():
        raise ValueError("Invalid year range. Requested year range is outside the available data.")

    df = df[(df["Year"] >= year_start) & (df["Year"] <= year_end)] # filter by year_start and year_end for range

    species_data = df.groupby(["datetime", "Species"])["AvgOfOrgPerL"].sum() #sum like species on same day
    species_wide = species_data.unstack(fill_value=0) #convert to wide format

    species_composition = species_wide.div(
        species_wide.sum(axis=1), axis=0
    ) * 100.   #calculate abundance as a %

    species_composition = species_composition.sort_index() #Sort dates chronologically

    # Plot
    fig, ax = plt.subplots(figsize=(14, 7))

    # Define a colour family for each genus
    genus_colours = {
        "Bosmina": "Blues",
        "Daphnia": "Greens",
        "Diaphanosoma": "Oranges",
        "Leptodora": "Reds",
        "Ceriodaphnia": "Purples"
    }

    # Create a colour for each species
    species_colours = {}

    for genus, colourmap in genus_colours.items():
        # Find all species belonging to this genus
        genus_species = [
            s for s in species_composition.columns
            if s.startswith(genus + " ")
        ]

        # Generate different shades within the colour family
        shades = plt.colormaps[colourmap](
            np.linspace(0.4, 0.85, len(genus_species))
        )

        for species, colour in zip(genus_species, shades):
            species_colours[species] = colour

    # Put colours in the same order as the columns in your graph
    colors = [
        species_colours.get(s, "grey")
        for s in species_composition.columns
    ]

    ax.stackplot(
        species_composition.index,
        species_composition.T,
        labels=species_composition.columns,
        colors=colors,
        alpha=0.9
    )

    ax.set_ylabel("Species composition (%)", fontsize=12)
    ax.set_xlabel("Sampling date", fontsize=12)
    ax.set_title("Plankton Species Composition Over Time", fontsize=15)

    ax.set_ylim(0, 100)
    ax.set_xlim(pd.Timestamp(f"{year_start}-01-01"), pd.Timestamp(f"{year_end}-12-31"))

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        title="Species",
        ncol=4,
        frameon=False
    )

    plt.tight_layout()
    return fig, ax, species_composition
