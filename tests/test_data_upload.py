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

#this test confirms that the uploaded data set is a pandas style data frame
#note: the uploaded data set is denoted as data and the function in question is named load_user_data
def test_load_user_data():
    """
    objective: confirm that function returns df from uploaded dataset
    author: lucyhege
    reviewer: ewanhendo
    category: smoke test 
    """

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
    objective: 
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


#pattern test is not applicable to this concept of data upload
#justification: The pattern test looks at the inputs and confirms that the set of outputs is what is expected, in data upload, 
#we are testing to make sure the inputs are in the proper format to be used within the datavisualization functions that will 
#be written. We do not yet care about any outputs, nor do we expect each uploaded personal dataset have a trend. In order to 
#properly statistically analyze the provided data sets, we must assume that these datasets are independent from the
#foundational dataset we the developer provide. We do not know the input of the uploaded data and hence we cannot apply a 
#test that assumes a pattern within the output. 