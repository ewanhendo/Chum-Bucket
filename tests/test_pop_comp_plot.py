"""
Tests for the plotting of plankton popuplation composition function
"""
import pytest
import numpy as np
<<<<<<< HEAD
import matplotlib as plt
=======
import matplotlib.pyplot as plt
>>>>>>> origin/main
import pandas as pd

#import plot population composition funtion
from chumbucket.Pop_comp_plot import pop_comp_plot

#Create dummy data set
@pytest.fixture
def test_zoo():
    return pd.DataFrame({
    "Year": [2000, 2000, 2001, 2001, 2002, 2002],
    "datetime": [
        "2000-01-01", "2000-01-01",
        "2001-01-01", "2001-01-01",
        "2002-01-01", "2002-01-01"
    ],
    "Species_name": [
        "Bosmina longirostris",
        "Daphnia pulex",
        "Bosmina longirostris",
        "Daphnia pulex",
        "Bosmina longirostris",
        "Daphnia pulex"
    ],
    "AvgOfOrgPerL": [10, 20, 15, 25, 20, 30]
})

#this test to make sure it generate plot
def test_pop_comp_plot(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: smoke test
    """
    #create plot from dummy data
    fig, axes, composition = pop_comp_plot(test_zoo, 2000, 2002)
    assert isinstance(fig, plt.Figure)
    assert len(axes.collections) > 0
    plt.close(fig) 

#makes sure generated plot makes base dataset 
def test_correct_year_and_comp(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: one-shot
    justification: run the code with dummy data set and check for correct output of years and composition values.
    """
    #define what we expect to see as a result
<<<<<<< HEAD
    expected_years = np.arrange [2000, 2001, 2002] 
    expected_composition= np.Dataframe ["Bosmina longirostris": [33.3, 37.5, 40.0]]
=======
    expected_years = np.arange(2000, 2003) 
    expected_composition = pd.Series([33.3, 37.5, 40])
>>>>>>> origin/main

    #run function with dummy data
    fig, axes, composition = pop_comp_plot(test_zoo, 2000, 2002)

    np.testing.assert_array_equal(composition.index.year, expected_years)  #check that years are correct
    np.isclose(composition["Bosmina longirostris"].values, expected_composition.values, atol=0.1) #check that composition is correct
   
    plt.close(fig)

def test_start_after_end(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: edge test
    justification: Make sure year range is valid. Return error if year_start is after the year_end.
    """
    with pytest.raises(
        ValueError,
        match="Invalid year range. year_start must be less than year_end",
    ):
        pop_comp_plot(test_zoo, 2002, 2000) #run function with earlier end year than start year

def test_outside_data_range(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: edge test
    justification: Make sure year range is valid. Return error if year_start or year_end are beyond the range of dataset.
    """
    with pytest.raises(
        ValueError,
        match="Invalid year range. Requested year range is outside the available data.",
    ):
        pop_comp_plot(test_zoo, 1999, 2005) #run function with dates outside of dummy data

def test_calculation_test(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: one-shot
    justification: make sure the caculation of composition is correct. Using dummy data, we check to makes sure the composition calculation
    matches what we would expect
    """
    fig, ax, composition = pop_comp_plot(test_zoo, 2000, 2001)
    assert np.isclose(composition["Bosmina longirostris"].iloc[0], 33.3, atol=0.05) #check that composition value calculated at 2000 is close to expected
    plt.close(fig)

def test_comp_equal_100(test_zoo):
    """
    author: ewanhendo
    reviewer: lucyhege
    category: pattern
    justification: make sure the sum compositions always equals a total of 100%. Using dummy data, sum the composition of all of the species
    verify is equals 100.
    """
<<<<<<< HEAD
    fig, ax, composition = pop_comp_function(test_zoo, 2000, 2001)
    assert np.isclose(composition["Bosmina longirostris"].iloc[0], 33.3) #check that composition value calculated at 2000 is close to expected
=======
    fig, axes, composition = pop_comp_plot(test_zoo, 2000, 2002)
    comp_totals = composition.sum(axis=1)
    assert np.allclose(comp_totals, 100, atol=0.05)
>>>>>>> origin/main
    plt.close(fig)
