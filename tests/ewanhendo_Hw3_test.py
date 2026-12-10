"""
Tests for the plotting of plankton popuplation composition function
"""
import pytest
import numpy as np
import matplotlib as plt

#import plot population composition funtion
from chumbucket import plot_pop_comp

#probably need some dummy data here but idk how to do that rn

#this test to make sure it generate plot
def test_pop_comp_plot():
    """
    author: ewanhendo
    reviewer: lucyhege
    category: smoke test
    """
    #create plot from dummy data
    fig, axes = pop_comp_plot(
        x = [2000, 2001, 2002, 2003]  #time
        series_a = [.2, .4, .6, .1] #% of population. Each series is a species
        series_b = [.3, .5, 0, .3]
        series_c = [.1, .1, .3, .2]
        series_d = [.4, 0, .1, .4]
    )
    assert isinstance(fig, plt.Figure)
    plt.close(fig)

#makes sure generated plot makes base dataset 
def test_base_dataset():
    """
    author: ewanhendo
    reviewer: lucyhege
    category: one-shot
    justification: run the code with our base dataset where we know the expected result
    """
    import cladocerans.csv
    expected_years = np.arrange [2000, 2001, 2002, 2003]
    expected_composition=     #not sure how to format this

    fig, axes = pop_comp_plot(
        x = [2000, 2001, 2002, 2003]  #time
        series_a = [.2, .4, .6, .1] #% of population. Each series is a species
        series_b = [.3, .5, 0, .3]
        series_c = [.1, .1, .3, .2]
        series_d = [.4, 0, .1, .4]
    )
    plt.close(fig)

def test_impossible_composition():
    """
    author: ewanhendo
    reviewer: lucyhege
    category: edge test
    justification: return error if the sum of the % of the population of the series is greater than 1
    """
    with pytest.raises(
        ValueError, 
        match="Incorrect input. Population composition must sum to 1"):
        
        fig, axes = pop_comp_plot(
        x = [2000, 2001, 2002, 2003]  #time
        series_a = [.4, .4, .6, .5] #% of population. Each series is a species
        series_b = [.3, .5, .2, .3]
        series_c = [.1, .1, .3, .2]
        series_d = [.4, .3, .1, .4]
    )

def test_calculation_test():
    """
    author: ewanhendo
    reviewer: lucyhege
    category: pattern
    justification: make sure the caculation of composition is consistent
    """
    import cladocerans.csv
    expected_composition = #set of values based on base data set

    pop_comp_plot()
    print species_composition #not sure quite how to do this, more of a draft here...
