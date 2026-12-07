"""
Tests for the plotting function
"""
import pytest
import numpy as np
import matplotlib as plt

#since we dont have code yet, this won't work??
from ChumBucket.ChumBucket import ChumBucket 

def test_smoke()
    """
    author: ewanhendo
    reviewer: 
    category: smoke test
    """
    ChumBucket()
    return 

def test_base_dataset()
    """
    author: ewanhendo
    reviewer: 
    category: one-shot
    justification: run the code with our base dataset where we know the expected result
    """
    import basedataset
    plt.show()
    return 

def test_too_many_series()
    """
    author: ewanhendo
    reviewer: 
    category: edge test
    justification: return error if attempt to plot more series than the package is intended for (3 series)
    """
    with pytest.raises(ValueError, match="Too many series. Must be =<3 series"):
        x = [1, 2, 3, 4, 5]
        series_a = [2, 4, 6, 8]
        series_b = [3, 5, 6, 10]
        series_c = [1, 2, 3, 4]
        series_d = [4, 8, 10, 12]
    return 

def test_same_plots()
    """
    author: ewanhendo
    reviewer: 
    category: pattern
    justification: run with base code multiple time to make sure same plots are returned
    I'm not really sure how to make this different than the one-shot, 
    does pattern work without a calculation?
    """
    return 