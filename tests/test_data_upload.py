# tests for data transformation for compatibility with plotting functions
# this function will take a personal dataset and manipulate it to reflect that of the foundational shad and algal dataset
# these manipulations will include proper date and time formatting, column mirroring, conversion of NAN values for processing,
# and conversion of value type for processing

# key imports
import pandas as pd
import pytest

from chumbucket.load_user_data import load_user_data

# note: the uploaded data set is denoted as data and the function in question is named load_user_data


# this test confirms that the uploaded data is transformed to a df
def test_load_user_data():
    """
    objective: confirm that function returns df from uploaded dataset
    author: lucyhege
    reviewer: ewanhendo
    category: smoke test
    """

    result = load_user_data("src/chumbucket/example_user_data/example_data_set.csv")
    assert isinstance(result, pd.DataFrame)


# this test confirms that dataset for upload is in the proper file type to be processed using the function load_user_data
def test_file_type():
    """
    objective: confirm data type within df is acceptable format for vizualization and that any other type raises error
    author: lucyhege
    reviewer: ewanhendo
    category: edge test
    """

    with pytest.raises(
        ValueError, match="file upload improper format: please upload .csv"
    ):
        load_user_data("src/chumbucket/example_user_data/example_data_set.txt")


# test proper conversion to datetime format
def test_datetime():
    """
    objective: confirm that datetime column is in datetime format
    author: lucyhege
    category: one-shot test
    """

    result = load_user_data("src/chumbucket/example_user_data/example_data_set.csv")

    assert pd.api.types.is_datetime64_any_dtype(
        result["datetime"]
    )  # check that the datetime column is in a relevant pandas datetime format
    assert (
        result["datetime"].notna().all()
    )  # check that each datetime row has a datetime value (includes NaT values)
    assert (
        "time" not in result.columns
    )  # check that 'time' column was properly dropped by function


# this test confirms that the total number of rows of data from a user data set matches the number of rows in the transformed df
def test_row_count_preservation():
    """
    objective: make sure that data points were preserved during transformation, no data should have been deleted only tranformed into nans
    author: lucyhege
    reviewer: ewanhendo
    category: pattern test
    """
    input_user_data = "src/chumbucket/example_user_data/example_data_set.csv"

    rows_input = len(pd.read_csv(input_user_data))
    output = load_user_data(input_user_data)

    assert len(output) == rows_input
