"""Shared fixtures for unit tests."""

import pandas as pd
import pytest

from src.data_loader import COLUMNS


@pytest.fixture()
def sample_df():
    """A small DataFrame mimicking NSL-KDD structure."""
    rows = [
        [0, "tcp", "http", "SF", 181, 5450, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 8, 8, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         9, 9, 1.0, 0.0, 0.11, 0.0, 0.0, 0.0, 0.0, 0.0, "normal", 20],
        [0, "udp", "private", "SF", 105, 146, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 1, 1, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         255, 1, 0.0, 0.06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "neptune", 15],
        [0, "tcp", "ftp_data", "SF", 491, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 2, 2, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         25, 1, 0.04, 0.04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "satan", 10],
        [0, "tcp", "smtp", "SF", 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 3, 3, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         5, 5, 1.0, 0.0, 0.2, 0.0, 0.0, 0.0, 0.0, 0.0, "guess_passwd", 5],
        [0, "tcp", "telnet", "SF", 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 1, 1, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         10, 10, 1.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, "buffer_overflow", 8],
        [0, "icmp", "eco_i", "SF", 20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 1, 1, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0,
         1, 1, 1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, "smurf", 3],
    ]
    return pd.DataFrame(rows, columns=COLUMNS)


@pytest.fixture()
def sample_csv(tmp_path, sample_df):
    """Write ``sample_df`` to a CSV and return the path."""
    path = tmp_path / "sample.csv"
    sample_df.to_csv(path, index=False, header=False)
    return path
