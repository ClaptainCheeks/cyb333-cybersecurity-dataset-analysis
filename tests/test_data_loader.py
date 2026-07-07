"""Unit tests for src.data_loader."""

import pandas as pd
import pytest

from src.data_loader import COLUMNS, get_dataset_shape, get_label_counts, load_dataset


class TestColumns:
    """Verify the COLUMNS constant is well-formed."""

    def test_column_count(self):
        assert len(COLUMNS) == 43

    def test_first_column(self):
        assert COLUMNS[0] == "duration"

    def test_last_column(self):
        assert COLUMNS[-1] == "difficulty"

    def test_label_column_present(self):
        assert "label" in COLUMNS

    def test_no_duplicates(self):
        assert len(COLUMNS) == len(set(COLUMNS))


class TestLoadDataset:
    """Tests for ``load_dataset``."""

    def test_load_from_filepath(self, sample_csv):
        df = load_dataset(filepath=sample_csv)
        assert isinstance(df, pd.DataFrame)
        assert list(df.columns) == COLUMNS

    def test_load_filepath_row_count(self, sample_csv):
        df = load_dataset(filepath=sample_csv)
        assert len(df) == 6

    def test_load_filepath_precedence_over_url(self, sample_csv):
        """filepath should be used even when url is also given."""
        df = load_dataset(url="http://invalid.example.com/bad.csv", filepath=sample_csv)
        assert len(df) == 6

    def test_load_missing_file_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_dataset(filepath=tmp_path / "nonexistent.csv")

    def test_columns_match_sample(self, sample_csv, sample_df):
        df = load_dataset(filepath=sample_csv)
        assert list(df.columns) == list(sample_df.columns)

    def test_load_from_explicit_url(self, sample_csv):
        """Passing a file:// URL exercises the url-only branch."""
        df = load_dataset(url=str(sample_csv))
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 6


class TestGetDatasetShape:
    def test_returns_tuple(self, sample_df):
        shape = get_dataset_shape(sample_df)
        assert isinstance(shape, tuple)

    def test_correct_shape(self, sample_df):
        assert get_dataset_shape(sample_df) == (6, 43)


class TestGetLabelCounts:
    def test_returns_series(self, sample_df):
        counts = get_label_counts(sample_df)
        assert isinstance(counts, pd.Series)

    def test_default_n(self, sample_df):
        counts = get_label_counts(sample_df)
        assert len(counts) <= 10

    def test_custom_n(self, sample_df):
        counts = get_label_counts(sample_df, n=2)
        assert len(counts) == 2

    def test_all_labels_present(self, sample_df):
        counts = get_label_counts(sample_df, n=20)
        expected_labels = {"normal", "neptune", "satan", "guess_passwd",
                           "buffer_overflow", "smurf"}
        assert set(counts.index) == expected_labels

    def test_counts_sum(self, sample_df):
        counts = get_label_counts(sample_df, n=20)
        assert counts.sum() == len(sample_df)
