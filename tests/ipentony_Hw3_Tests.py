"""
Tests for function that calculates average species 
composition over a desired time range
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
    composition over the entire time range of the dataset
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
    justification:
    """
    return
