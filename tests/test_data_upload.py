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

#Lucy tests for proper data upload to package

#key imports 
import pandas as pd
import pytest

#this test confirms that the uploaded data set is a pandas style data frame
#note: the uploaded data set is denoted as data and output must be a pd.df
def confirm_dataframe(data):
    """
    objective: confirm that uploaded data set is in acceptable format to be vizualtized with built functions
    author: lucyhege
    reviewer:
    category: smoke test
    """
    return isinstance(data, pd.DataFrame),

#this test confirms that data frame has the proper data types within it in order to maintain ease and unifromity for data vizualization
def confirm_data_type(dataframe):
    """
    objective: confirm data type within df is acceptable format for vizualization and that bad types raise error
    author: Lucy
    reviewer:
    category: edge test
    """
    return isinstance.d.types(dataframe,(datetime, float64, int))
    

def convert_missings_to_nans(dataframe):
    """
    objective: confirm any missing values commonly denoted as '-', 'M', or '-999' in large historical data sets are converted to nans
    author: Lucy
    reviewer:
    category: one-shot test
    """
    missing = [" ", "", "N/A", "na", "null", "-", "-999", "nan", "NAN"]
    if dataframe (missing = true):
        return pytest.raises(ValueError, match= "data input contains invalid missing data values")
    else:
        return(dataframe)


#pattern test is not applicable to this concept of data upload
#justification: The pattern test looks at the inputs and confirms that the set of outputs is what is expected, in data upload, 
#we are testing to make sure the inputs are in the proper format to be used within the datavisualization functions that will 
#be written. We do not yet care about any outputs, nor do we expect each uploaded personal dataset have a trend. In order to 
#properly statistically analyze the provided data sets, we must assume that these datasets are independent from the
#foundational dataset we the developer provide. We do not know the input of the uploaded data and hence we cannot apply a 
#test that assumes a pattern within the output. 