"""
Tests for function that calculates average species 
compositions over a desired time range
"""
import pytest
import numpy as np
import matplotlib as plt
from chumbucket.avg_composition import avg_composition 

def test_smoke():
    """
    author: ipentony
    reviewer: 
    category: smoke test
    justification: making sure the function runs 
    - when it is called with no inputs it will output the average species 
    compositions over the entire time range of the dataset
    """
    avg_composition()
    return 

def test_oneshot():
    """
    author: ipentony
    reviewer: 
    category: one-shot test
    justification: the species Bosmina liederi has only one measurement of 2.187
    in the time range 1950-1951, so this one-shot test uses this known case
    where the average composition of just the species Bosmina liederi between
    1950 and 1951 should return 2.187
    """
    np.testing.assert_allclose(avg_composition(1950,1951,species = "Bosmina liederi"), 2.187)
    return 

def test_years_out_of_order():
    """
    author: ipentony
    reviewer: 
    category: edge test
    justification: ensuring the function outputs a ValueError when the
    inputted years are out of order 
    """
    with pytest.raises(ValueError, match="Invalid time range: years are out of order"):
            avg_composition(2020, 2010)
    return 

def test_pattern():
    """
    author: ipentony
    reviewer: 
    category: pattern test
    justification: the basic calculation that the avg_composition function is completing 
    is to calculate the mean of a set of values. this pattern test checks that calculation
    for a suite of vectors of increasing size, but all comprised of equally spaced entries
    between 0 and 1, so the known mean of each of them is 0.5
    """
    def test(count):
         vec = np.linspace(0,1,count)
         assert np.isclose(avg_composition(vec),0.5)
         return

    # run the test for a large number of iterations
    for count in range(10, 1000, 10):
         test(count)
    return

