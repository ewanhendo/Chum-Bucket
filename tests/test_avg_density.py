"""
Tests for function that calculates average species
densities over a desired time range
"""

import numpy as np
import pandas as pd
import pytest

from chumbucket.avg_density import avg_density


# creating a dummy dataset for the tests below
def dummy_plankton_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            # random, not based on actual data
            "Year": [1950, 1950, 1951, 1952, 1953],
            "Species_name": [
                "Bosmina liederi",
                "Bosmina coregoni",
                "Bosmina coregoni",
                "Bosmina liederi",
                "Bosmina coregoni",
            ],
            "AvgOfOrgPerL": [2.187, 1.5, 0.5, 1.0, 2.1],
        }
    )


def test_smoke():
    """
    author: ipentony
    reviewer: katie-hippe
    category: smoke test
    justification: making sure the function runs
    - when it is called with no inputs but the data frame,
    it will output a data frame with two columns:
    one column for each species present in the dataset,
    one column for the average avgOfOrgPL for each species
    over the entire time range of the dataset
    """
    df = avg_density(dummy_plankton_df())
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_oneshot():
    """
    author: ipentony
    reviewer: katie-hippe
    category: one-shot test
    justification: in the dummy data above,
    the species Bosmina liederi has only one measurement of 2.187
    in the time range 1950-1951, so this one-shot test uses this known case
    where the average composition of just the species Bosmina liederi between
    1950 and 1951 should return 2.187
    """

    result = avg_density(dummy_plankton_df(), 1950, 1951, species="Bosmina liederi")
    np.testing.assert_allclose(result["AvgOfOrgPerL"].iloc[0], 2.187)


def test_years_out_of_order():
    """
    author: ipentony
    reviewer: katie-hippe
    category: edge test
    justification: ensuring the function outputs a ValueError when the
    inputted years are out of order
    """
    with pytest.raises(ValueError, match="Invalid time range: years are out of order"):
        avg_density(dummy_plankton_df(), 1953, 1950)


def test_pattern():
    """
    author: ipentony
    reviewer: katie-hippe
    category: pattern test
    justification: the basic calculation that the avg_composition function is completing
    is to calculate the mean of a set of values. this pattern test checks that calculation
    for a suite of dataframes of increasing size, but all comprised only of the species
    "Bosmina liederi", and the avgOfOrgPL values are equally spaced between 0 and 1,
    so the known mean of the species is 0.5
    """

    def test(count):
        data = pd.DataFrame(
            {
                "Year": [1950] * count,
                "Species_name": ["Bosmina liederi"] * count,
                "AvgOfOrgPerL": np.linspace(0, 1, count),
            }
        )

        result = avg_density(data)
        assert result.loc[0, "Species_name"] == "Bosmina liederi"
        assert np.isclose(result.loc[0, "AvgOfOrgPerL"], 0.5)

    # run the test for a large number of iterations
    for count in range(10, 1000, 10):
        test(count)
