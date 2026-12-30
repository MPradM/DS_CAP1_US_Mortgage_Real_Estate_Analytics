"""Full-rank OLS helpers and complete-case logging for Notebook 5."""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd
import statsmodels.api as sm

from .features import assert_full_rank_features


@dataclass(frozen=True)
class OlsFitResult:
    """Container for OLS fit metrics and complete-case audit counts."""

    n_input: int
    n_complete_case: int
    n_dropped_predictor_na: int
    r2: float
    adj_r2: float
    rmse: float
    aic: float
    model: sm.regression.linear_model.RegressionResultsWrapper


def fit_full_rank_ols(
    df: pd.DataFrame,
    target_col: str,
    feature_cols: list[str],
) -> OlsFitResult:
    """Fit an intercept-included OLS model after checking feature rank."""
    validated_cols = assert_full_rank_features(df, feature_cols)
    subset = df[[target_col, *validated_cols]].apply(pd.to_numeric, errors="coerce")
    n_input = int(len(subset))

    complete = subset.dropna()
    n_complete = int(len(complete))
    n_dropped = n_input - n_complete

    y = complete[target_col].to_numpy(dtype=float)
    X = sm.add_constant(complete[validated_cols].to_numpy(dtype=float), has_constant="add")
    fit = sm.OLS(y, X).fit()

    preds = fit.predict(X)
    rmse = float(np.sqrt(np.mean((y - preds) ** 2)))

    return OlsFitResult(
        n_input=n_input,
        n_complete_case=n_complete,
        n_dropped_predictor_na=n_dropped,
        r2=float(fit.rsquared),
        adj_r2=float(fit.rsquared_adj),
        rmse=rmse,
        aic=float(fit.aic),
        model=fit,
    )