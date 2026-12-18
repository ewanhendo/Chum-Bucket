# load in the data, internal to the package

# imports
from importlib.resources import files

import pandas as pd

# find where the data is
DATA_PKG = files("chumbucket") / "data"


# helper functions to load in the three datafiles
def load_cladocerans() -> pd.DataFrame:
    """load zooplankton data"""
    with (DATA_PKG / "cladocerans.csv").open("rb") as f:
        df = pd.read_csv(f)
    df["datetime"] = pd.to_datetime(df["Date"], format="%Y-%m-%d")
    # note to self to add extra features and remove them from my plotting function
    return df


def load_shad_pop() -> pd.DataFrame:
    """load shad population (usgs, wdfw)"""
    with (DATA_PKG / "shad_pop.csv").open("rb") as f:
        return pd.read_csv(f)


def load_muckleshoot_shad() -> pd.DataFrame:
    """load shad data from muckleshoot (shad/net CPUE)"""
    with (DATA_PKG / "muckleshoot_shad.csv").open("rb") as f:
        return pd.read_csv(f)
