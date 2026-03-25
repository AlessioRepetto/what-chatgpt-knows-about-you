"""
eda_utils.py
------------
Reusable EDA helper functions for the survey analysis notebook.

Functions
---------
set_palette             : Return a consistent custom color palette.
describe_discrete_column: Frequency table + count plot for discrete numeric columns.
describe_cat_column     : Frequency table + vertical count plot for categorical columns.
describe_cat_column_h   : Frequency table + horizontal count plot for categorical columns
                          (preferred when there are many categories).
cat_cat_rel             : Chi-squared test + stacked bar chart for two categorical columns.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency


# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------

def set_palette(n_colors: int = 10) -> list:
    """Return a list of hex color strings for consistent plot styling.

    Parameters
    ----------
    n_colors : int
        Number of colors needed. Up to 20 uses a fixed custom palette;
        above 20 falls back to seaborn's 'husl' palette.

    Returns
    -------
    list
        List of hex color strings of length *n_colors*.
    """
    if n_colors <= 20:
        custom_palette = [
            "#7a5195", "#2f4b7c", "#1a759f", "#8ac926", "#f9c74f",
            "#f8961e", "#d62828", "#003f5c", "#f95d6a", "#bc5090",
            "#58508d", "#a05195", "#ff595e", "#ffca3a", "#76c893",
            "#1982c4", "#ff7c43", "#d45087", "#6a4c93", "#ffa600",
        ]
        return custom_palette[:n_colors]
    return sns.color_palette("husl", n_colors)


# ---------------------------------------------------------------------------
# Univariate — discrete numeric
# ---------------------------------------------------------------------------

def describe_discrete_column(data: pd.DataFrame, c: str) -> None:
    """Print a frequency table and count plot for a discrete numeric column.

    Parameters
    ----------
    data : pd.DataFrame
        Input dataframe.
    c : str
        Name of the discrete numeric column to describe.
    """
    print(f"Description of column '{c}'")
    print(f"  Missing values: {data[c].isna().sum()}")

    temp_df = (
        data[c]
        .value_counts()
        .reset_index()
        .rename(columns={c: f"{c} values", "count": "Absolute frequency"})
        .sort_values("Absolute frequency", ascending=False)
    )
    temp_df["Relative frequency (%)"] = round(
        temp_df["Absolute frequency"] / data.shape[0] * 100, 2
    )
    display(temp_df)

    fig, ax = plt.subplots(figsize=(12, 5))
    sns.histplot(
        data=data,
        x=c,
        discrete=True,
        shrink=0.8,
        color="#355C7D",
        bins=np.arange(data[c].min(), data[c].max() + 1, 1),
    )
    ax.bar_label(ax.containers[0], color="black", fontsize=10)
    sns.despine()
    plt.xticks(np.arange(data[c].min(), data[c].max() + 1, 1))
    plt.suptitle(
        f"Number of occurrences for each value of column '{c}'",
        fontsize=14,
        ha="left",
        fontweight="bold",
        x=0.1,
    )
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------------------
# Univariate — categorical (vertical)
# ---------------------------------------------------------------------------

def describe_cat_column(
    data: pd.DataFrame, c: str, resort: bool = True
) -> None:
    """Print a frequency table and vertical count plot for a categorical column.

    Parameters
    ----------
    data : pd.DataFrame
        Input dataframe.
    c : str
        Name of the categorical column to describe.
    resort : bool
        If True (default), bars are ordered by descending frequency.
    """
    print(f"Description of column '{c}'")
    print(f"  Missing values: {data[c].isna().sum()}")

    temp_df = (
        data[c]
        .value_counts()
        .reset_index()
        .rename(columns={c: f"{c} values", "count": "Absolute frequency"})
        .sort_values("Absolute frequency", ascending=False)
    )
    temp_df["Relative frequency (%)"] = round(
        temp_df["Absolute frequency"] / data.shape[0] * 100, 2
    )
    display(temp_df)

    non_null = data[data[c].notna()]
    fig, ax = plt.subplots(figsize=(12, 5))
    order = non_null[c].value_counts().index if resort else None
    sns.countplot(data=non_null, x=c, order=order, color="#355C7D")
    ax.bar_label(ax.containers[0], color="black", fontsize=10)
    sns.despine()
    plt.suptitle(
        f"{c} — values distribution",
        fontsize=14,
        weight="bold",
        ha="left",
        x=0.05,
    )
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------------------
# Univariate — categorical (horizontal)
# ---------------------------------------------------------------------------

def describe_cat_column_h(
    data: pd.DataFrame,
    c: str,
    resort: bool = True,
    custom_title: str = "",
) -> None:
    """Print a frequency table and horizontal count plot for a categorical column.

    Preferred over :func:`describe_cat_column` when the column has many
    distinct values, since longer labels are more readable on the y-axis.

    Parameters
    ----------
    data : pd.DataFrame
        Input dataframe.
    c : str
        Name of the categorical column to describe.
    resort : bool
        If True (default), bars are ordered by descending frequency.
    custom_title : str
        If provided, overrides the auto-generated plot title.
    """
    print(f"Description of column '{c}'")
    print(f"  Missing values: {data[c].isna().sum()}")

    temp_df = (
        data[c]
        .value_counts()
        .reset_index()
        .rename(columns={c: f"{c} values", "count": "Absolute frequency"})
        .sort_values("Absolute frequency", ascending=False)
    )
    temp_df["Relative frequency (%)"] = round(
        temp_df["Absolute frequency"] / data.shape[0] * 100, 2
    )
    display(temp_df)

    figsize = (9, 10) if temp_df.shape[0] > 6 else (9, 5)
    fig, ax = plt.subplots(figsize=figsize)
    non_null = data[data[c].notna()]
    order = non_null[c].value_counts().index if resort else None
    sns.countplot(data=non_null, y=c, order=order, color="#355C7D")
    ax.bar_label(ax.containers[0], color="black", fontsize=10)
    sns.despine()

    title = custom_title if custom_title else f"Number of occurrences for each value of column '{c}'"
    plt.suptitle(title, ha="left", fontsize=14, fontweight="bold", x=0.0)
    plt.subplots_adjust(top=0.93)
    plt.show()


# ---------------------------------------------------------------------------
# Bivariate — categorical × categorical
# ---------------------------------------------------------------------------

def cat_cat_rel(
    df: pd.DataFrame,
    ccol1: str,
    ccol2: str,
    legend_title: str = "",
    clr: list = [],
    rotate_tab: bool = False,
) -> None:
    """Chi-squared test + stacked bar chart for two categorical columns.

    Prints whether the Chi-squared test rejects independence, shows a
    contingency table (counts), and displays a normalised stacked bar chart
    so that within-group proportions are immediately visible.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    ccol1 : str
        Name of the first categorical column (row variable in the
        contingency table; hue in the stacked bar chart).
    ccol2 : str
        Name of the second categorical column (column variable;
        y-axis of the stacked bar chart).
    legend_title : str
        Optional title for the chart legend.
    clr : list
        Optional explicit ordering / subset of *ccol1* categories.
    rotate_tab : bool
        If True, transpose the displayed contingency table.
    """
    contingency_table = pd.crosstab(df[ccol1], df[ccol2])
    chi2, pval, dof, expected = chi2_contingency(contingency_table)

    if pval >= 0.05:
        print(
            f"Chi-squared test: cannot reject independence between "
            f"'{ccol1}' and '{ccol2}' (p={pval:.4f})"
        )
    else:
        print(
            f"Chi-squared test: '{ccol1}' and '{ccol2}' are dependent "
            f"(p={pval:.4f})"
        )

    sort_val = df[ccol1].value_counts().index[-1]
    contingency_table_p = (
        pd.crosstab(df[ccol2], df[ccol1], normalize="index")
        .sort_values(by=sort_val, ascending=False)
    )

    if clr:
        contingency_table = contingency_table.loc[clr]
        contingency_table_p = contingency_table_p[clr]

    display(contingency_table.T if rotate_tab else contingency_table)

    count = df[ccol2].nunique()
    palette = set_palette(n_colors=len(clr) if clr else len(contingency_table_p.columns))
    contingency_table_p.plot(
        kind="barh",
        stacked=True,
        figsize=(5, count + 1),
        color=sns.set_palette(palette),
    )

    loc_kwargs = {"loc": "upper left", "bbox_to_anchor": (1, 1)}
    if legend_title:
        loc_kwargs["title"] = legend_title
    plt.legend(**loc_kwargs)

    sns.despine()
    plt.suptitle(
        f"Distribution of {ccol2} by {ccol1}",
        fontsize=14,
        weight="bold",
        ha="left",
        x=0.0,
    )
    plt.subplots_adjust(top=0.9)
    plt.show()
