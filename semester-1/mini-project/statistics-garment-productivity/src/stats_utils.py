"""
Semester 1 | Statistics Mini Project
Hypothesis testing utility functions for garment productivity analysis.
"""

import numpy as np
import pandas as pd
from scipy import stats
from scipy.stats import ttest_ind, f_oneway, chisquare, shapiro
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm


def z_test_one_sample(sample: np.ndarray, pop_mean: float, pop_std: float, alternative: str = "greater"):
    """One-sample Z-test. alternative: 'greater' | 'less' | 'two-sided'"""
    n = len(sample)
    z_stat = (np.mean(sample) - pop_mean) / (pop_std / np.sqrt(n))
    if alternative == "greater":
        p_value = 1 - stats.norm.cdf(z_stat)
    elif alternative == "less":
        p_value = stats.norm.cdf(z_stat)
    else:
        p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
    conclusion = "Reject H0" if p_value < 0.05 else "Fail to Reject H0"
    print(f"Z-stat: {z_stat:.4f} | p-value: {p_value:.4f} | {conclusion}")
    return z_stat, p_value


def two_sample_ttest(g1: np.ndarray, g2: np.ndarray, alpha: float = 0.05):
    """Independent samples t-test."""
    t_stat, p_value = ttest_ind(g1, g2)
    conclusion = "Reject H0" if p_value < alpha else "Fail to Reject H0"
    print(f"T-stat: {t_stat:.4f} | p-value: {p_value:.4f} | {conclusion}")
    return t_stat, p_value


def one_way_anova(*groups, alpha: float = 0.05):
    """One-way ANOVA."""
    f_stat, p_value = f_oneway(*groups)
    conclusion = "Significant difference exists" if p_value < alpha else "No significant difference"
    print(f"F-stat: {f_stat:.4f} | p-value: {p_value:.4f} | {conclusion}")
    return f_stat, p_value


def two_way_anova(df: pd.DataFrame, formula: str):
    """Two-way ANOVA using OLS formula."""
    model = ols(formula, data=df).fit()
    return anova_lm(model, typ=2)


def chi_square_gof(observed: np.ndarray, expected_probs: np.ndarray):
    """Chi-square goodness of fit."""
    expected = expected_probs * sum(observed)
    chi2_stat, p_value = chisquare(f_obs=observed, f_exp=expected)
    conclusion = "Reject H0" if p_value < 0.05 else "Fail to Reject H0"
    print(f"Chi2-stat: {chi2_stat:.4f} | p-value: {p_value:.4f} | {conclusion}")
    return chi2_stat, p_value
