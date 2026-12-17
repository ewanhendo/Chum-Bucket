# testing script for the plotting shad function

# imports
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest  # run pytest -v to see results from all testing functions

from chumbucket.shad_functions import plot_species_vs_shad


# first, need some dummy data to test out our functions with
# this is dummy zooplankton data
@pytest.fixture
def valid_zoo_df() -> pd.DataFrame:
    """3 samples per year over 6 years (2010-2021) with all required columns

    Data is right-skewed for ease of testing later on"""
    years = list(range(2010, 2022))
    rows = []
    for i, y in enumerate(years):
        base = 0.5 + 0.25 * i  # right skewed
        samples = [
            (f"{y}-05-15", base),
            (f"{y}-07-15", base + 0.2),  # change in population within a year
            (f"{y}-09-15", base + 2.0),
        ]
        for date_str, density in samples:
            rows.append(
                {
                    "Year": y,
                    "Date": pd.to_datetime(date_str),
                    "Species_name": "Bosmina liederi",
                    "Lifestage": "Total females (mature + immature)",
                    "AvgOfOrgPerL": density,
                }
            )

    df = pd.DataFrame(rows)
    df["Year"] = df["Year"].astype("int64")
    return df


# next, dummy shad data, with all the required information for the boxplot
@pytest.fixture
def valid_shad_df() -> pd.DataFrame:
    years = list(range(2015, 2022))
    return pd.DataFrame(
        {
            # just kinda random
            "Year": pd.Series(years, dtype="int64"),
            "Lower whisker": [1.0, 2.0, 1.5, 3.0, 2.5, 4.0, 3.5],
            "Q1": [3.0, 4.0, 3.5, 5.0, 4.5, 6.0, 5.5],
            "Median": [5.0, 6.0, 5.5, 7.0, 6.5, 8.0, 7.5],
            "Q3": [7.0, 8.0, 7.5, 9.0, 8.5, 10.0, 9.5],
            "Upper whisker": [9.0, 10.0, 9.5, 11.0, 10.5, 12.0, 11.5],
        }
    )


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
        shad_ms_df=valid_shad_df,
        species_name="Bosmina liederi",
    )
    # did it plot?
    assert isinstance(fig, plt.Figure)
    assert len(axes) == 2
    plt.close(fig)


# one shot test: this makes sure the data is formatted correctly
def test_one_shot_exact_zoo_mean_and_years(valid_zoo_df, valid_shad_df):
    """
    author: katie-hippe
    reviewer: ipentony
    category: one-shot test
    """
    # first calculate the expected years and means based on the dummy data
    expected_years = np.arange(2010, 2022, dtype=float)
    expected_means = (0.5 + 2.2 / 3.0) + 0.25 * np.arange(12, dtype=float)

    fig, (ax_zoo, _) = plot_species_vs_shad(
        zoo_df=valid_zoo_df,
        shad_ms_df=valid_shad_df,
        species_name="Bosmina liederi",
        agg="mean",
    )

    line = ax_zoo.lines[0]
    # using allclose to account for any floating point errors
    # grab the data returned to make the plot and ensure it's right
    np.testing.assert_allclose(line.get_xdata(), expected_years)
    np.testing.assert_allclose(line.get_ydata(), expected_means)
    plt.close(fig)


# now, edge test, making sure this ends in an error
# if the user puts in an invalid species name
def test_edge_invalid_species_name(valid_zoo_df, valid_shad_df):
    """
    author: katie-hippe
    reviewer: ipentony
    category: edge test
    """

    with pytest.raises(
        ValueError,
        match="No rows found for species_name='fake species'",
    ):
        plot_species_vs_shad(
            zoo_df=valid_zoo_df,
            shad_ms_df=valid_shad_df,
            species_name="fake species",
        )


# now, a pattern test! this makes sure that if we call different aggregation functions,
# they return in the right order
def test_pattern_agg_ordering(valid_zoo_df, valid_shad_df):
    """
    author: katie-hippe
    reviewer: ipentony
    category: pattern test
    """
    results = {}
    for agg in ("median", "mean", "max"):
        fig, (ax_zoo, _) = plot_species_vs_shad(
            zoo_df=valid_zoo_df,
            shad_ms_df=valid_shad_df,
            species_name="Bosmina liederi",
            agg=agg,
        )
        results[agg] = ax_zoo.lines[0].get_ydata()
        plt.close(fig)

    # because the data is right-skewed, we expect the median < mean < max
    assert np.all(results["median"] < results["mean"])
    assert np.all(results["mean"] < results["max"])
