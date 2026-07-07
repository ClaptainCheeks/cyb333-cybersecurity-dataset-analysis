"""Visualization helpers for the NSL-KDD cybersecurity dataset."""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns


def plot_attack_category_distribution(df, ax=None):
    """Bar chart of attack-category counts.

    Parameters
    ----------
    df : pandas.DataFrame
        Must contain an ``attack_category`` column.
    ax : matplotlib.axes.Axes, optional

    Returns
    -------
    matplotlib.axes.Axes
    """
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 5))
    df["attack_category"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Attack Category Distribution")
    ax.set_xlabel("Attack Category")
    ax.set_ylabel("Count")
    return ax


def plot_protocol_vs_attack(df, ax=None):
    """Count-plot of protocol type coloured by attack category.

    Parameters
    ----------
    df : pandas.DataFrame
        Must contain ``protocol_type`` and ``attack_category`` columns.
    ax : matplotlib.axes.Axes, optional

    Returns
    -------
    matplotlib.axes.Axes
    """
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 6))
    sns.countplot(data=df, x="protocol_type", hue="attack_category", ax=ax)
    ax.set_title("Protocol Type vs Attack Category")
    return ax


def plot_correlation_heatmap(corr, ax=None):
    """Heatmap of a correlation matrix.

    Parameters
    ----------
    corr : pandas.DataFrame
        Correlation matrix (e.g. from ``preprocessing.compute_correlation_matrix``).
    ax : matplotlib.axes.Axes, optional

    Returns
    -------
    matplotlib.axes.Axes
    """
    if ax is None:
        _, ax = plt.subplots(figsize=(14, 10))
    sns.heatmap(corr, cmap="coolwarm", linewidths=0.1, ax=ax)
    ax.set_title("Feature Correlation Heatmap")
    return ax


def plot_src_bytes_by_attack(df, ax=None):
    """Box-plot of source bytes by attack category (log scale).

    Parameters
    ----------
    df : pandas.DataFrame
        Must contain ``attack_category`` and ``src_bytes`` columns.
    ax : matplotlib.axes.Axes, optional

    Returns
    -------
    matplotlib.axes.Axes
    """
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x="attack_category", y="src_bytes", data=df, ax=ax)
    ax.set_yscale("log")
    ax.set_title("Source Bytes by Attack Category (Log Scale)")
    return ax
