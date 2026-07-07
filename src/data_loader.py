"""Data loading utilities for the NSL-KDD cybersecurity dataset."""

import pandas as pd


DATASET_URL = (
    "https://raw.githubusercontent.com/defcom17/NSL_KDD/master/KDDTrain+.csv"
)

COLUMNS = [
    "duration",
    "protocol_type",
    "service",
    "flag",
    "src_bytes",
    "dst_bytes",
    "land",
    "wrong_fragment",
    "urgent",
    "hot",
    "num_failed_logins",
    "logged_in",
    "num_compromised",
    "root_shell",
    "su_attempted",
    "num_root",
    "num_file_creations",
    "num_shells",
    "num_access_files",
    "num_outbound_cmds",
    "is_host_login",
    "is_guest_login",
    "count",
    "srv_count",
    "serror_rate",
    "srv_serror_rate",
    "rerror_rate",
    "srv_rerror_rate",
    "same_srv_rate",
    "diff_srv_rate",
    "srv_diff_host_rate",
    "dst_host_count",
    "dst_host_srv_count",
    "dst_host_same_srv_rate",
    "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate",
    "dst_host_srv_serror_rate",
    "dst_host_rerror_rate",
    "dst_host_srv_rerror_rate",
    "label",
    "difficulty",
]


def load_dataset(url=None, filepath=None):
    """Load the NSL-KDD dataset from a URL or local file path.

    Parameters
    ----------
    url : str, optional
        Remote CSV URL. Defaults to ``DATASET_URL``.
    filepath : str or pathlib.Path, optional
        Local CSV path. Takes precedence over *url* when provided.

    Returns
    -------
    pandas.DataFrame
        The loaded dataset with standard column names.

    Raises
    ------
    FileNotFoundError
        If *filepath* does not exist.
    ValueError
        If neither *url* nor *filepath* resolves to a valid source.
    """
    if filepath is not None:
        return pd.read_csv(filepath, names=COLUMNS)
    source = url if url is not None else DATASET_URL
    return pd.read_csv(source, names=COLUMNS)


def get_dataset_shape(df):
    """Return the shape (rows, columns) of the dataframe."""
    return df.shape


def get_label_counts(df, n=10):
    """Return the top *n* label value counts.

    Parameters
    ----------
    df : pandas.DataFrame
    n : int

    Returns
    -------
    pandas.Series
    """
    return df["label"].value_counts().head(n)
