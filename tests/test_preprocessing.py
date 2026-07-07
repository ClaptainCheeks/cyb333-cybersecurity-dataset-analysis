"""Unit tests for src.preprocessing."""

import numpy as np
import pandas as pd
import pytest

from src.preprocessing import (
    ATTACK_MAP,
    compute_correlation_matrix,
    get_attack_category_counts,
    map_attack_categories,
    select_numeric_features,
)


class TestAttackMap:
    """Validate the ATTACK_MAP constant."""

    def test_normal_maps_to_normal(self):
        assert ATTACK_MAP["normal"] == "Normal"

    def test_dos_labels(self):
        dos_labels = {"neptune", "smurf", "back", "teardrop", "pod"}
        for lbl in dos_labels:
            assert ATTACK_MAP[lbl] == "DoS"

    def test_probe_labels(self):
        probe_labels = {"satan", "ipsweep", "portsweep", "nmap"}
        for lbl in probe_labels:
            assert ATTACK_MAP[lbl] == "Probe"

    def test_r2l_labels(self):
        r2l_labels = {"guess_passwd", "ftp_write", "imap", "phf",
                       "multihop", "warezmaster", "warezclient"}
        for lbl in r2l_labels:
            assert ATTACK_MAP[lbl] == "R2L"

    def test_u2r_labels(self):
        u2r_labels = {"buffer_overflow", "loadmodule", "rootkit"}
        for lbl in u2r_labels:
            assert ATTACK_MAP[lbl] == "U2R"

    def test_categories_are_exhaustive(self):
        expected = {"Normal", "DoS", "Probe", "R2L", "U2R"}
        assert set(ATTACK_MAP.values()) == expected

    def test_total_entries(self):
        assert len(ATTACK_MAP) == 20


class TestMapAttackCategories:
    def test_adds_column(self, sample_df):
        result = map_attack_categories(sample_df)
        assert "attack_category" in result.columns

    def test_does_not_mutate_input(self, sample_df):
        original_cols = list(sample_df.columns)
        map_attack_categories(sample_df)
        assert list(sample_df.columns) == original_cols

    def test_normal_mapping(self, sample_df):
        result = map_attack_categories(sample_df)
        normal_rows = result[result["label"] == "normal"]
        assert (normal_rows["attack_category"] == "Normal").all()

    def test_dos_mapping(self, sample_df):
        result = map_attack_categories(sample_df)
        neptune = result[result["label"] == "neptune"]
        assert (neptune["attack_category"] == "DoS").all()
        smurf = result[result["label"] == "smurf"]
        assert (smurf["attack_category"] == "DoS").all()

    def test_probe_mapping(self, sample_df):
        result = map_attack_categories(sample_df)
        satan = result[result["label"] == "satan"]
        assert (satan["attack_category"] == "Probe").all()

    def test_r2l_mapping(self, sample_df):
        result = map_attack_categories(sample_df)
        gp = result[result["label"] == "guess_passwd"]
        assert (gp["attack_category"] == "R2L").all()

    def test_u2r_mapping(self, sample_df):
        result = map_attack_categories(sample_df)
        bo = result[result["label"] == "buffer_overflow"]
        assert (bo["attack_category"] == "U2R").all()

    def test_unmapped_label_becomes_nan(self):
        df = pd.DataFrame({"label": ["unknown_attack"]})
        result = map_attack_categories(df)
        assert result["attack_category"].isna().all()

    def test_custom_map(self):
        df = pd.DataFrame({"label": ["foo", "bar"]})
        custom = {"foo": "CategoryA", "bar": "CategoryB"}
        result = map_attack_categories(df, attack_map=custom)
        assert list(result["attack_category"]) == ["CategoryA", "CategoryB"]

    def test_preserves_original_columns(self, sample_df):
        result = map_attack_categories(sample_df)
        for col in sample_df.columns:
            assert col in result.columns


class TestGetAttackCategoryCounts:
    def test_returns_series(self, sample_df):
        df = map_attack_categories(sample_df)
        counts = get_attack_category_counts(df)
        assert isinstance(counts, pd.Series)

    def test_sum_equals_total(self, sample_df):
        df = map_attack_categories(sample_df)
        counts = get_attack_category_counts(df)
        assert counts.sum() == len(df)

    def test_expected_categories(self, sample_df):
        df = map_attack_categories(sample_df)
        counts = get_attack_category_counts(df)
        assert set(counts.index) == {"Normal", "DoS", "Probe", "R2L", "U2R"}

    def test_dos_count(self, sample_df):
        df = map_attack_categories(sample_df)
        counts = get_attack_category_counts(df)
        assert counts["DoS"] == 2


class TestSelectNumericFeatures:
    def test_excludes_string_columns(self, sample_df):
        numeric = select_numeric_features(sample_df)
        for col in ["protocol_type", "service", "flag", "label"]:
            assert col not in numeric.columns

    def test_includes_numeric_columns(self, sample_df):
        numeric = select_numeric_features(sample_df)
        assert "duration" in numeric.columns
        assert "src_bytes" in numeric.columns
        assert "dst_bytes" in numeric.columns

    def test_return_type(self, sample_df):
        assert isinstance(select_numeric_features(sample_df), pd.DataFrame)

    def test_row_count_unchanged(self, sample_df):
        numeric = select_numeric_features(sample_df)
        assert len(numeric) == len(sample_df)


class TestComputeCorrelationMatrix:
    def test_returns_dataframe(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        assert isinstance(corr, pd.DataFrame)

    def test_square_matrix(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        assert corr.shape[0] == corr.shape[1]

    def test_diagonal_is_one(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        diag = pd.Series(np.diag(corr.values))
        non_nan = diag.dropna()
        np.testing.assert_array_almost_equal(non_nan.values, np.ones(len(non_nan)))

    def test_symmetric(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        pd.testing.assert_frame_equal(corr, corr.T)

    def test_values_in_range(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        vals = corr.values[~np.isnan(corr.values)]
        assert (vals >= -1.0 - 1e-9).all()
        assert (vals <= 1.0 + 1e-9).all()
