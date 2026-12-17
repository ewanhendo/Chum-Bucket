user_data_lookup = {
    "datetime": ["date", "datetime", "dt", "Date", "DATE"],
    "time": ["time", "TIME", "timestamp", "time of day"],
    "Station": [
        "station_id",
        "station",
        "location",
        "site",
        "station_ID",
        "STATION_ID",
        "station id",
        "Station",
        "station",
    ],
    "Population Count": "(?i)count|cnt",  # select for any coloumn name containing count or cnt, not case sensitive (i?)
    "Dissolved Oxygen": [
        "DO (mg/l)",
        "dissolved oxygen (mg/l)",
        "DO",
        "dissolved_oxygen",
        "dissolved_oxygen_mg/l",
        "do",
        "dissolved_oxygen_mgl",
    ],
    "Temperature": [
        "temp_c",
        "tempc",
        "tmpc",
        "temp",
        "temp_f",
        "tempf",
        "Temp",
        "tmpf",
        "temperature",
        "Temperature",
        "Temperature (F)",
        "Temperature (C)",
    ],
    "pH": ["ph", "PH", "pH"],
    "Turbidity": [
        "NTU",
        "ntu",
        "Turbidity (NTU)",
        "turbidity_ntu",
        "turbidity (ntu)",
        "turb",
        "TSS",
        "OD",
        "optical_density",
        "optical density",
        "Optical Density",
    ],
    "Nitrogen Concentration": [
        "N",
        "n_conc",
        "n (mg/l)",
        "n_mgl",
        "N_mgl",
        "nit_conc",
        "nit",
        "Nit",
        "Nit_conc",
    ],
    "Phosphorus Concentration": [
        "P",
        "p_conc",
        "p (mg/l)",
        "p_mgl",
        "P_mgl",
        "phos_conc",
        "phos",
        "Phos",
        "phos_mgl",
        "Phos_mgl",
    ],
}

accepted_nans = {"nan", "Nan", "NaN", "NAN", "-999", "-", "", "M", "N/A", "n/a", "m"}

import pandas as pd


def load_user_data(
    user_data="Chum-Bucket/src/chumbucket/example_user_data/example_user_data.csv",
):  # user_data variable will change according to location of desired dataset for upload
    """
    Transforms user provided data set (.csv) to dataframe with common stucture with foundational data sets. Drops unrecognized column names to streamline cooperation with plotting functions. In the event of individual 'date' and 'time' columns, the function combines 'date' and 'time' columns into a single 'datetime' column for uniformity and ease of selecting study periods within plotting functions. Functions converts accepted nan types to pandas recongized nan values for proper handling and conversion when plotting. Create known and uniform column names to accessibily call specific varaibles wihtin the package and plotting fucntions. This function ultimately allows user data to be passed to package plotting functions for comparision to the foundational datasets.

    Args:
    user_data (.csv): user provided data set, must be input at .csv type file
    user_data_lookup (dict): dictionary of accepted parameters with every form of accepted parameter input style type. Provided by package, no changed necessary, if parameter is not represented in the user_data_lookup dict it will be dropped from the dataframe
    accepted_nans (set): list of accepted ways to represent nans within uploaded dataset

    Returns:
    df_mapped (pd.DataFrame): pandas type dataframe with accepted parameters transitioned to uniform coloumn names. Maximum of 9 columns will be output as described in user_data_lookup.

    Raises:
    ValueError: If the input file type is not a .csv type file
    ValueError: If the input user dataset does not have a recongized 'date' or 'time' column paired with a recognized parameter column. If the user dataset does not contain the accepted parameters as defined by user_data_lookup, no df can be output

    """

    from pathlib import Path

    # check csv file type
    user_data = Path(user_data)
    if user_data.suffix.lower() != ".csv":
        # raise csv error : file upload improper format: please upload .csv
        raise ValueError("file upload improper format: please upload .csv")

    df = pd.read_csv(
        (user_data), na_values=accepted_nans
    )  # load user file path and file name, trasnforming nans to 'NaN'

    remap_column_names = {}
    for recognized_name, accepted in user_data_lookup.items():
        # check if any column contains count, filter to it and rename it?
        if isinstance(
            accepted, str
        ):  # if the lookup tabe is a string, not a list like others (this only happens for count)
            match = df.filter(
                regex=accepted
            ).columns  # anything that contains count|cnt are accepted
        else:  # every thing else in the lookup table is accepted
            match = [
                c for c in df.columns if c in accepted
            ]  # for each column in the dataframe, if its in accepted, put it in matches
        for col in match:
            remap_column_names[col] = (
                recognized_name  # remap df cols with recognized names
            )

    df_mapped = df.rename(columns=remap_column_names)[
        list(dict.fromkeys(remap_column_names.values()))
    ]  # remap all accepted col names in dict order

    # confrim that remapped columns contain a recongized parameter AND a date column to outpus a valid df, else raise error
    found = set(remap_column_names.values())
    parameters = found - {
        "datetime",
        "time",
        "Station",
    }  # exclude from recognized parameters as they give no information for comparison

    if "datetime" not in found or not parameters:
        raise ValueError(
            "file format error: failure to identify recognized parameter and date columns, please check column names"
        )

    # add a feature to combine date and time columns into one value
    if "datetime" in df_mapped.columns and "time" in df_mapped.columns:
        df_mapped["datetime"] = pd.to_datetime(
            df_mapped["datetime"].astype(str) + " " + df_mapped["time"].astype(str),
            format="%m/%d/%Y %H:%M",
            errors="coerce",
        )  # if a file has both a date and time column of strings, combine the two into one with the following format
        df_mapped = df_mapped.drop(
            columns="time"
        )  # drop time column in returned df_mapped

    elif (
        "datetime" in df_mapped.columns
    ):  # if file only had date column, convert to datetime
        df_mapped["datetime"] = pd.to_datetime(df_mapped["datetime"], errors="coerce")

    return df_mapped
