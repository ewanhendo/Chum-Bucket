# shad functions 
# functions that deal with the addition of shad data, both the shad/net CPUE data from Muckleshoot
# and the population estimates from USGS and WDFW

# plot_species_vs_shad(zoo_df, shad_ms_df, species_name, agg, lifestage, ax)
#   plotting function that overlays a given zooplankton species (aggregated to a user-specified yearly
#   metric) with the boxplot of Muckleshoot CPUE


# imports
import matplotlib.pyplot as plt
import pandas as pd


# plot_species_vs_shad
def plot_species_vs_shad(
    zoo_df: pd.DataFrame,
    shad_ms_df: pd.DataFrame,
    species_name: str,
    agg: str = "mean",
    lifestage: str | None = None,
    ax: plt.Axes | None = None,
) -> tuple[plt.Figure, tuple[plt.Axes, plt.Axes]]:
    """
    Overlay a species' annual density and Muckleshoot shad/net ranges.

    Calculates the yearly metric for a user-specified zooplankton species,
    then constructs a time series overlaid with Muckleshoot shad/net CPUE data.

    Args:
        zoo_df (pd.DataFrame): Zooplankton species foundational dataset.
        shad_ms_df (pd.DataFrame): Muckleshoot CPUE data with whisker and quartile columns.
        species_name (str): Zooplankton species of interest.
        agg (str, optional): Aggregation function to apply ('mean', 'median', 'max').
            Defaults to "mean".
        lifestage (str, optional): Optional zooplankton lifecycle filter. Defaults to None.
        ax (plt.Axes, optional): Existing axis to plot onto. Defaults to None.

    Returns:
        tuple[plt.Figure, tuple[plt.Axes, plt.Axes]]: A tuple containing the primary
        figure and a secondary nested tuple of the dual-scaled axes (ax_zoo, ax_shad).
    
    Raises:
        ValueError: If 'zoo_df' or 'shad_ms_df' are missing required columns.
        ValueError: If an unsupported 'agg' function string is passed.
        ValueError: If the filtered 'zoo_df' yields an empty dataset.
    """

    # first, double check that our zooplankton function has the required 
    required_zoo = {"Year", "Species_name", "AvgOfOrgPerL"}
    missing_zoo = required_zoo - set(zoo_df.columns)
    if missing_zoo:
        raise ValueError(f"zoo_df missing required columns: {sorted(missing_zoo)}")

    # also need to have enough in the shad dataset to plot 
    required_shad = {"Year", "Lower whisker", "Q1", "Median", "Q3", "Upper whisker"}
    missing_shad = required_shad - set(shad_ms_df.columns)
    if missing_shad:
        raise ValueError(f"shad_ms_df missing required columns: {sorted(missing_shad)}")

    # only mean, median, or max aggregations supported
    if agg not in {"mean", "median", "max"}:
        raise ValueError("agg must be one of 'mean', 'median', or 'max'")

    # edit the zooplankton_df such that its organized by year
    df = zoo_df.copy()
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["AvgOfOrgPerL"] = pd.to_numeric(df["AvgOfOrgPerL"], errors="coerce")
    df = df.dropna(subset=["Year", "AvgOfOrgPerL"])
    df["Year"] = df["Year"].astype(int)

    # filter to just the species of interest
    df = df[df["Species_name"] == species_name]
    if lifestage is not None and "Lifestage" in df.columns:
        df = df[df["Lifestage"] == lifestage]

    if df.empty:
        raise ValueError(f"No rows found for species_name={species_name!r}")

    # aggregate according to user-specified agg function
    annual_species = (
        getattr(df.groupby("Year")["AvgOfOrgPerL"], agg)()
        .reset_index()
        .sort_values("Year")
    )

    # create the axis (unless the user had a different vision in mind)
    if ax is None:
        fig, ax_zoo = plt.subplots(figsize=(9.5, 5))
    else:
        ax_zoo = ax
        fig = ax_zoo.figure

    # twinx feature allows us to overlay the graphs
    ax_shad = ax_zoo.twinx()

    # colors! to make clear which data came from which source
    zoo_color = "#0f766e"
    shad_stem_color = "#b45309"
    shad_box_color = "#d97706"
    shad_med_color = "#78350f"

    # left axis: species annual summary
    zoo_line = ax_zoo.plot(
        annual_species["Year"],
        annual_species["AvgOfOrgPerL"],
        marker="o",
        linewidth=1.8,
        color=zoo_color,
        label=f"{species_name} ({agg} Org/L)",
        zorder=3,
    )
    ax_zoo.set_xlabel("Year")
    ax_zoo.set_ylabel(f"{species_name} — {agg.title()} Org / L", color=zoo_color)
    ax_zoo.tick_params(axis="y", colors=zoo_color)
    ax_zoo.spines["left"].set_color(zoo_color)
    ax_zoo.spines["left"].set_linewidth(1.4)
    ax_zoo.grid(True, linestyle="--", alpha=0.35)

    # right axis: Muckleshoot shad/net whisker + Q1-Q3 + median
    shad_sorted = shad_ms_df.sort_values("Year")
    years = shad_sorted["Year"].to_numpy(dtype=float)
    lows = shad_sorted["Lower whisker"].to_numpy(dtype=float)
    q1s = shad_sorted["Q1"].to_numpy(dtype=float)
    meds = shad_sorted["Median"].to_numpy(dtype=float)
    q3s = shad_sorted["Q3"].to_numpy(dtype=float)
    highs = shad_sorted["Upper whisker"].to_numpy(dtype=float)

    ax_shad.vlines(years, lows, highs, color=shad_stem_color, linewidth=1.4, zorder=2)
    iqr_bars = ax_shad.vlines(
        years,
        q1s,
        q3s,
        color=shad_box_color,
        linewidth=6.5,
        alpha=0.8,
        label="Shad / Net (Q1–Q3)",
        zorder=4,
    )
    med_pts = ax_shad.scatter(
        years,
        meds,
        color=shad_med_color,
        s=32,
        label="Shad / Net (Median)",
        zorder=5,
    )

    ax_shad.set_ylabel("Muckleshoot Shad / Net", color=shad_box_color)
    ax_shad.tick_params(axis="y", colors=shad_box_color)
    ax_shad.spines["right"].set_color(shad_box_color)
    ax_shad.spines["right"].set_linewidth(1.4)

    # combine legends from both axes in one place
    handles = zoo_line + [iqr_bars, med_pts]
    labels = [h.get_label() for h in handles]
    ax_zoo.legend(handles, labels, loc="upper left", frameon=True)

    ax_zoo.set_title(f"{species_name} vs. Muckleshoot Shad / Net")
    fig.tight_layout()

    # return the plotting object
    return fig, (ax_zoo, ax_shad)