# testing script for the plotting shad function

# imports
import matplotlib
matplotlib.use("Agg")  # Headless backend for pytest in Unix/CI environments
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from chumbucket.shad_functions import plot_species_vs_shad

# first, need some dummy data to test out our functions with
# this is dummy zooplankton data
@pytest.fixture
def valid_zoo_df() -> pd.DataFrame:
    """12 annual/dated records with integer Year, datetime Date, and numeric density."""
    years = list(range(2010, 2022))
    return pd.DataFrame({
        "Year": pd.Series(years, dtype="int64"),
        "Date": pd.to_datetime([f"{y}-07-15" for y in years]),
        "Species_name": ["Bosmina liederi"] * len(years),
        "Lifestage": ["Total females (mature + immature)"] * len(years),
        "AvgOfOrgPerL": np.linspace(0.5, 4.0, len(years)),
    })

# next, dummy shad data, with all the required information for the boxplot
@pytest.fixture
def valid_shad_df() -> pd.DataFrame:
    years = list(range(2015, 2022))
    return pd.DataFrame({
        "Year": pd.Series(years, dtype="int64"),
        "Lower whisker": [1.0, 2.0, 1.5, 3.0, 2.5, 4.0, 3.5],
        "Q1": [3.0, 4.0, 3.5, 5.0, 4.5, 6.0, 5.5],
        "Median": [5.0, 6.0, 5.5, 7.0, 6.5, 8.0, 7.5],
        "Q3": [7.0, 8.0, 7.5, 9.0, 8.5, 10.0, 9.5],
        "Upper whisker": [9.0, 10.0, 9.5, 11.0, 10.5, 12.0, 11.5],
    })


# now we can get into the testing!

# first, smoke test: 
def test_smoke_requires_pandas_dataframes(valid_zoo_df, valid_shad_df):
    """
    author: katie-hippe
    reviewer: ipentony
    category: smoke test
    """

    # just grab an initial plot
    fig, axes = plot_species_vs_shad(
        zoo_df=valid_zoo_df,
        boxplot_df=valid_shad_df,
        species_name="Bosmina liederi",
    )
    assert isinstance(fig, plt.Figure)
    assert len(axes) == 2
    plt.close(fig)

        
def test_edge_invalid_species_name(valid_zoo_df, valid_shad_df):
    """
        author: katie-hippe
        reviewer: ipentony
        category: edge test
        """

    with pytest.raises(
        ValueError,
        match="No rows found for species_name=fake species",
    ):
        plot_species_vs_shad(
            zoo_df=valid_zoo_df,
            boxplot_df=valid_shad_df,
            species_name="fake species",
        )