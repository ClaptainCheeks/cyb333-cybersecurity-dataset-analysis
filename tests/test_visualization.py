"""Unit tests for src.visualization."""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest

from src.preprocessing import compute_correlation_matrix, map_attack_categories
from src.visualization import (
    plot_attack_category_distribution,
    plot_correlation_heatmap,
    plot_protocol_vs_attack,
    plot_src_bytes_by_attack,
)


@pytest.fixture(autouse=True)
def _close_figures():
    """Close all matplotlib figures after each test to free memory."""
    yield
    plt.close("all")


@pytest.fixture()
def categorised_df(sample_df):
    return map_attack_categories(sample_df)


class TestPlotAttackCategoryDistribution:
    def test_returns_axes(self, categorised_df):
        ax = plot_attack_category_distribution(categorised_df)
        assert isinstance(ax, matplotlib.axes.Axes)

    def test_title(self, categorised_df):
        ax = plot_attack_category_distribution(categorised_df)
        assert ax.get_title() == "Attack Category Distribution"

    def test_xlabel(self, categorised_df):
        ax = plot_attack_category_distribution(categorised_df)
        assert ax.get_xlabel() == "Attack Category"

    def test_ylabel(self, categorised_df):
        ax = plot_attack_category_distribution(categorised_df)
        assert ax.get_ylabel() == "Count"

    def test_uses_provided_axes(self, categorised_df):
        _, ax = plt.subplots()
        returned = plot_attack_category_distribution(categorised_df, ax=ax)
        assert returned is ax

    def test_has_bars(self, categorised_df):
        ax = plot_attack_category_distribution(categorised_df)
        assert len(ax.patches) > 0


class TestPlotProtocolVsAttack:
    def test_returns_axes(self, categorised_df):
        ax = plot_protocol_vs_attack(categorised_df)
        assert isinstance(ax, matplotlib.axes.Axes)

    def test_title(self, categorised_df):
        ax = plot_protocol_vs_attack(categorised_df)
        assert ax.get_title() == "Protocol Type vs Attack Category"

    def test_uses_provided_axes(self, categorised_df):
        _, ax = plt.subplots()
        returned = plot_protocol_vs_attack(categorised_df, ax=ax)
        assert returned is ax

    def test_has_bars(self, categorised_df):
        ax = plot_protocol_vs_attack(categorised_df)
        assert len(ax.patches) > 0


class TestPlotCorrelationHeatmap:
    def test_returns_axes(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        ax = plot_correlation_heatmap(corr)
        assert isinstance(ax, matplotlib.axes.Axes)

    def test_title(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        ax = plot_correlation_heatmap(corr)
        assert ax.get_title() == "Feature Correlation Heatmap"

    def test_uses_provided_axes(self, sample_df):
        corr = compute_correlation_matrix(sample_df)
        _, ax = plt.subplots()
        returned = plot_correlation_heatmap(corr, ax=ax)
        assert returned is ax


class TestPlotSrcBytesByAttack:
    def test_returns_axes(self, categorised_df):
        ax = plot_src_bytes_by_attack(categorised_df)
        assert isinstance(ax, matplotlib.axes.Axes)

    def test_title(self, categorised_df):
        ax = plot_src_bytes_by_attack(categorised_df)
        assert ax.get_title() == "Source Bytes by Attack Category (Log Scale)"

    def test_log_scale(self, categorised_df):
        ax = plot_src_bytes_by_attack(categorised_df)
        assert ax.get_yscale() == "log"

    def test_uses_provided_axes(self, categorised_df):
        _, ax = plt.subplots()
        returned = plot_src_bytes_by_attack(categorised_df, ax=ax)
        assert returned is ax
