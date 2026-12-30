"""Feature validation and collinearity guards for Notebook 5 OLS."""

from __future__ import annotations

from collections.abc import Iterable
import numpy as np
import pandas as pd

DEFAULT_BASE_FEATURES: tuple[str, ...] = (
    "debt",
    "bad_debt",
    "pct_own",
    "family_mean",
    "hi_mean",
    "pop_density",
    "weighted_median_age",
    "rent_pct_of_income",
)

FORBIDDEN_IDENTITY_COMBOS: tuple[tuple[str, ...], ...] = (
    ("debt", "bad_debt", "good_debt"),
)


def assert_full_rank_features(
    df: pd.DataFrame,
    features: Iterable[str] = DEFAULT_BASE_FEATURES,
) -> list[str]:
    """Validate requested features exist and guard against known exact identities."""
    cols = list(features)
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise KeyError(f"Missing required feature columns: {missing}")

    col_set = set(cols)
    for combo in FORBIDDEN_IDENTITY_COMBOS:
        if set(combo).issubset(col_set):
            raise ValueError(
                f"Collinear identity detected in feature set: {combo}. "
                "Drop exact linear combinations before fitting primary OLS."
            )

    numeric_matrix = df[cols].apply(pd.to_numeric, errors="coerce").dropna().to_numpy(dtype=float)
    if numeric_matrix.size > 0:
        rank = int(np.linalg.matrix_rank(numeric_matrix))
        if rank < len(cols):
            raise ValueError(
                f"Design matrix is rank-deficient (rank={rank} < n_features={len(cols)})."
            )
    return cols


def clip_frame_quantiles(
    df: pd.DataFrame,
    columns: Iterable[str],
    lower_q: float = 0.01,
    upper_q: float = 0.99,
) -> pd.DataFrame:
    """Return a copy with selected numeric columns clipped to [lower_q, upper_q]."""
    out = df.copy()
    for col in columns:
        if col in out.columns:
            s = pd.to_numeric(out[col], errors="coerce")
            lo, hi = s.quantile([lower_q, upper_q])
            out[col] = s.clip(lower=lo, upper=hi)
    return out