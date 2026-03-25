"""
scripts/
--------
Utility modules for the survey analysis project.

Modules
-------
eda_utils   : Reusable EDA helper functions (plots, frequency tables,
              chi-squared tests).
gdpr_data   : Static GDPR taxonomy — category mapping and seed terms
              used for zero-shot semantic classification.
"""

from scripts.eda_utils import (
    set_palette,
    describe_discrete_column,
    describe_cat_column,
    describe_cat_column_h,
    cat_cat_rel,
)

from scripts.gdpr_data import GDPR_PROTECTED_DATA, TOPICS_SEEDS

__all__ = [
    "set_palette",
    "describe_discrete_column",
    "describe_cat_column",
    "describe_cat_column_h",
    "cat_cat_rel",
    "GDPR_PROTECTED_DATA",
    "TOPICS_SEEDS",
]
