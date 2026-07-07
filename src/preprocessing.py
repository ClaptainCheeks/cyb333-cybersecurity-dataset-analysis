"""Preprocessing utilities for the NSL-KDD cybersecurity dataset."""

import numpy as np
import pandas as pd


ATTACK_MAP = {
    "normal": "Normal",
    "neptune": "DoS",
    "smurf": "DoS",
    "back": "DoS",
    "teardrop": "DoS",
    "pod": "DoS",
    "satan": "Probe",
    "ipsweep": "Probe",
    "portsweep": "Probe",
    "nmap": "Probe",
    "guess_passwd": "R2L",
    "ftp_write": "R2L",
    "imap": "R2L",
    "phf": "R2L",
    "multihop": "R2L",
    "warezmaster": "R2L",
    "warezclient": "R2L",
    "buffer_overflow": "U2R",
    "loadmodule": "U2R",
    "rootkit": "U2R",
}


def map_attack_categories(df, attack_map=None):
    """Add an ``attack_category`` column derived from ``label``.

    Parameters
    ----------
    df : pandas.DataFrame
        Must contain a ``label`` column.
    attack_map : dict, optional
        Custom mapping from label → category.  Defaults to ``ATTACK_MAP``.

    Returns
    -------
    pandas.DataFrame
        A copy of *df* with the new column appended.
    """
    mapping = attack_map if attack_map is not None else ATTACK_MAP
    result = df.copy()
    result["attack_category"] = result["label"].map(mapping)
    return result


def get_attack_category_counts(df):
    """Return value counts for the ``attack_category`` column.

    Parameters
    ----------
    df : pandas.DataFrame
        Must contain an ``attack_category`` column.

    Returns
    -------
    pandas.Series
    """
    return df["attack_category"].value_counts()


def select_numeric_features(df):
    """Return only the numeric columns of *df*.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    pandas.DataFrame
    """
    return df.select_dtypes(include=[np.number])


def compute_correlation_matrix(df):
    """Compute and return the Pearson correlation matrix of numeric columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    pandas.DataFrame
        Correlation matrix.
    """
    numeric_df = select_numeric_features(df)
    return numeric_df.corr()
