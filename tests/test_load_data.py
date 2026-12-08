# test out the data loading functions

# imports
from io import BytesIO
import pandas as pd
import pytest

# import specifically where i have the load_data functions
import chumbucket.load_data as loader  

# this way we can grab all the loading functions at once
@pytest.mark.parametrize(
    "load_fn",
    [
        loader.load_cladocerans,
        loader.load_shad_pop,
        loader.load_muckleshoot_shad,
    ],
)

# smoke test just to make sure it loads something, anything
def test_smoke_loaders_return_non_empty_dataframe(load_fn):
    df = load_fn()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty