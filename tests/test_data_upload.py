#format 
#```python
#def some_smoke_test(arg1: int):
"""
    author: ianqs
    reviewer: eleftasia
    category: smoke test
"""
#    return arg1 + 1
#...
#```

# Lucy tests for data transformation for compatibility with plotting functions
# this function will take a personal dataset and manipulate it to reflect that of the foundational shad and algal dataset
# these manipulations will include proper date and time formatting, column mirroring, conversion of NAN values for processing,
# and conversion of value type for processing

#key imports 
import pandas as pd
import numpy as np
import pytest

from chumbucket import load_user_data
#note: the uploaded data set is denoted as data and the function in question is named load_user_data

#this test confirms that the uploaded data set is a pandas style data frame
def test_load_user_data():
    """
    objective: confirm that function returns df from uploaded dataset
    author: lucyhege
    reviewer: ewanhendo
    category: smoke test 
    """
    load_user_data()

    return (pd.DataFrame)

#this test confirms that dataset for upload is in the proper file type to be processed using the function load_user_data
def test_file_type():
    """
    objective: confirm data type within df is acceptable format for vizualization and that any other type raises error
    author: lucyhege
    reviewer: ewanhendo
    category: edge test
    """
    
    with pytest.raises(ValueError, match= "file upload improper format: please upload .csv"):
        load_user_data("example_data_set.txt")
    return 

# this test confirms that the function selected only one data variable to compare against the foundational data set
def test_data_selection():
    """
    objective: limit selection of added parameters to keep feed to plotting function streamlined
    author: lucyhege
    reviewer: ewanhendo
    category: one-shot test
    """
    expected_columns = ["date", "station_ID", "dissolved_oxygen_mgl"] 

    result = convert_user_data("example_data_set.csv")

    assert isinstance(result, pd.DataFrame)
    assert result.shape[1] == 3
    assert list(result.columns) == expected_columns
    return 

#this test confirms that the total number of rows of data from a user data set matches the number of rows in the transformed df
def test_row_count_preservation():
    """
        objective: make sure that data points were preserved during transformation, no data should have been deleted only tranformed into nans
        author: lucyhege
        reviewer: ewanhendo
        category: one-shot test
        """
    input_user_data = "example_data_set.csv"

    rows_input = len(pd.read_csv(input_user_data))
    output = load_user_data(input_user_data)

    assert len(output) == rows_input
    return