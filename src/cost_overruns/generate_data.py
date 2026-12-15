"""
Generated with planet express

Step 2: choose the emissions threshold and turn the topped-up data into a
P(GHG_sum_em_m2a > threshold) lookup table.

Depends on cost_overruns.synthesise_ghg.py (step 1) for build(), p_above(), combo_space(),
plausible(), FEATS, TARGET.

Usage
  python threshold_selection.py                              # 75th pct of real data
  python threshold_selection.py --strategy balanced
  python threshold_selection.py --strategy explicit --value 20
  python threshold_selection.py --strategy max_separation
  python threshold_selection.py --strategy sweep --method empirical
  python threshold_selection.py --reference-use-type "Single family house"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from cost_overruns.synthesise_ghg import (FEATS, TARGET, build, combo_space, p_above)

REAL = "real"
LOOKUP_OUT = Path("ghg_probability_lookup.csv")
SWEEP_OUT = Path("ghg_threshold_sweep.csv")

GRID_Q = np.round(np.arange(0.05, 1.00, 0.05), 2)


# ----------------------------- helpers --------------------------------
def _subset(df, combo, real_only=False):
    sub = df.loc[df["source"] == REAL] if real_only else df
    for k, v in combo.items():
        sub = sub[sub[k].astype(str) == str(v)]
    return sub


def _cells(df, plausible_only=True):
    space = combo_space(df)
    if plausible_only:
        space = space[space["plausible"]]
    return space[FEATS].to_dict("records")


def _p_above(df, combo, threshold, method):
    """p_above with a guard for cells having < 2 rows (sd is undefined there)."""
    sub = _subset(df, combo)
    x = sub[TARGET].to_numpy()
    if x.size < 2:
        return float((x > threshold).mean()) if x.size else float("nan")
    return p_above(df, combo, threshold, method)


def cell_stats(df, combo):
    """Row counts + provenance for one combination."""
    sub = _subset(df, combo)
    x = sub[TARGET].to_numpy()
    if x.size == 0:
        return {"n_rows": 0, "n_real": 0, "extrapolated": True,
                "max_pool_level": -1, "mean": np.nan, "median": np.nan}
    return {
        "n_rows": int(x.size),
        "n_real": int((sub["source"] == REAL).sum()),
        "extrapolated": bool(sub["extrapolated"].any()),
        "max_pool_level": int(sub["pool_level"].max()),
        "mean": round(float(x.mean()), 2),
        "median": round(float(np.median(x)), 2),
    }


def real_values(df, use_type=None, struct_type=None):
    sub = df.loc[df["source"] == REAL]
    if use_type:
        sub = sub[sub["use_type"] == use_type]
    if struct_type:
        sub = sub[sub["struct_type"] == struct_type]
    return sub[TARGET].to_numpy()


def candidate_thresholds(df, use_type=None, dp=1):
    """Quantile grid of the real target distribution -> threshold candidates."""
    return np.unique(np.round(np.quantile(real_values(df, use_type), GRID_Q), dp))


# --------------------------- threshold sweeps --------------------------
def sweep(df, thresholds, method="lognormal", plausible_only=True):
    recs = []
    for combo in _cells(df, plausible_only):
        st = cell_stats(df, combo)
        for t in thresholds:
            p = _p_above(df, combo, float(t), method)
            recs.append({**combo, **st, "threshold": float(t),
                         "p_above": p, "p_below": 1.0 - p,
                         "is_extreme": bool(np.isfinite(p) and (p < 0.05 or p > 0.95))})
    return pd.DataFrame(recs)


def spread_by_threshold(df, thresholds=None, method="lognormal",
                        plausible_only=True):
    """For each candidate threshold: how much do combinations differ?
    High sd_p  -> the threshold separates feature combinations well.
    High frac_extreme -> most cells saturate at ~0 or ~1 (uninformative).
    """
    if thresholds is None:
        thresholds = candidate_thresholds(df)
    sw = sweep(df, thresholds, method, plausible_only)
    g = sw.groupby("threshold")
    tab = pd.DataFrame({
        "mean_p": g["p_above"].mean(),
        "sd_p": g["p_above"].std(),
        "iqr_p": g["p_above"].apply(lambda s: s.quantile(.75) - s.quantile(.25)),
        "frac_extreme": g["is_extreme"].mean(),
        "n_cells": g.size(),
    }).reset_index()
    return tab.sort_values("sd_p", ascending=False).reset_index(drop=True)


# --------------------------- threshold choice --------------------------
def choose_threshold(df, strategy="quantile", q=0.75, value=None,
                     use_type=None, method="lognormal", dp=1):
    """Returns (threshold, rationale)."""
    if strategy == "explicit":
        if value is None:
            raise ValueError("strategy='explicit' needs value=<number>")
        return float(value), "user-supplied (benchmark / regulation / target)"

    if strategy == "quantile":
        x = real_values(df, use_type)
        ref = f" ({use_type})" if use_type else ""
        return (float(np.round(np.quantile(x, q), dp)),
                f"{q:.0%} quantile of real data{ref}")

    if strategy == "balanced":
        x = real_values(df, use_type)
        return (float(np.round(np.median(x), dp)),
                "median of real data -> most stable P(>t) estimates")

    if strategy == "max_separation":
        tab = spread_by_threshold(df, method=method)
        best = tab.iloc[0]
        return (float(best["threshold"]),
                f"max separation across combinations (sd_p={best['sd_p']:.3f}, "
                f"mean_p={best['mean_p']:.3f})")

    raise ValueError(f"unknown strategy: {strategy}")


# ------------------------------ outputs --------------------------------
def build_lookup(df, threshold, method="lognormal", plausible_only=True,
                 out=LOOKUP_OUT):
    """The table your app reads: one row per combination, P(>t) and P(<t)."""
    recs = []
    for combo in _cells(df, plausible_only):
        st = cell_stats(df, combo)
        p = _p_above(df, combo, float(threshold), method)
        recs.append({**combo, **st, "threshold": float(threshold),
                     "method": method, "p_above": p, "p_below": 1.0 - p})
    lut = pd.DataFrame(recs).sort_values("p_above", ascending=False)
    lut.to_csv(out, index=False)
    return lut


def query(lut, **combo):
    """Look up a combination, e.g. query(lut, use_type='Non-residential')."""
    sub = lut
    for k, v in combo.items():
        sub = sub[sub[k].astype(str) == str(v)]
    return sub


def validate_against_real(df, threshold, method="lognormal", min_real=10):
    """Honesty check: compare P(>t) from all rows vs real rows only,
    for combinations that have enough REAL data to trust."""
    real_df = df.loc[df["source"] == REAL]
    rows = []
    for combo in _cells(df):
        st = cell_stats(df, combo)
        if st["n_real"] < min_real:
            continue
        p_real = _p_above(real_df, combo, float(threshold), method)
        p_all = _p_above(df, combo, float(threshold), method)
        rows.append({
            "cell": "|".join(str(combo[f]) for f in FEATS),
            "n_real": st["n_real"],
            "p_real_only": round(p_real, 3),
            "p_with_synth": round(p_all, 3),
            "abs_diff": round(abs(p_all - p_real), 3),
        })
    out = pd.DataFrame(rows)
    if out.empty:
        print(f"\nvalidation: no combination has >= {min_real} real rows")
        return out
    print(f"\nvalidation on {len(out)} data-rich combinations: "
          f"mean |diff| = {out['abs_diff'].mean():.3f}, "
          f"max = {out['abs_diff'].max():.3f}")
    return out


# -------------------------------- main ---------------------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategy", default="quantile",
                    choices=["quantile", "balanced", "max_separation",
                             "explicit", "sweep"])
    ap.add_argument("--value", type=float, default=None)
    ap.add_argument("--q", type=float, default=0.75)
    ap.add_argument("--method", default="lognormal",
                    choices=["lognormal", "empirical"])
    ap.add_argument("--reference-use-type", default=None,
                    help="anchor the quantile on one use_type (data is ~87%% "
                         "single-family, so a global quantile is a "
                         "single-family quantile)")
    ap.add_argument("--n-target", type=int, default=20)
    args = ap.parse_args()

    df, coverage = build(n_target=args.n_target)

    print("\nreal-data target distribution:")
    x = real_values(df)
    print(pd.Series(np.percentile(x, [10, 25, 50, 75, 90, 95]),
                    index=["p10", "p25", "p50", "p75", "p90", "p95"]).round(2).to_string())

    print("\nthreshold candidates (quantiles of real data):")
    print(candidate_thresholds(df, args.reference_use_type).tolist())

    tab = spread_by_threshold(df, method=args.method)
    print("\nseparation by candidate threshold (top 8):")
    print(tab.head(8).round(3).to_string(index=False))
    tab.to_csv(SWEEP_OUT, index=False)

    if args.strategy == "sweep":
        sw = sweep(df, candidate_thresholds(df), method=args.method)
        sw.to_csv(SWEEP_OUT.with_name("ghg_full_sweep.csv"), index=False)
        print(f"\nfull sweep written -> ghg_full_sweep.csv ({len(sw)} rows)")
    else:
        t, why = choose_threshold(df, strategy=args.strategy, q=args.q,
                                  value=args.value,
                                  use_type=args.reference_use_type,
                                  method=args.method)
        print(f"\nchosen threshold : {t}   [{why}]")

        lut = build_lookup(df, t, method=args.method)
        print(f"lookup written   -> {LOOKUP_OUT} ({len(lut)} combinations)")
        print("\nmost and least emission-intensive combinations:")
        cols = ["use_type", "struct_type", "bldg_roof_type",
                "bldg_floors_ag", "bldg_floors_bg", "n_real", "p_above"]
        print(pd.concat([lut[cols].head(5), lut[cols].tail(5)]).to_string(index=False))

        validate_against_real(df, t, method=args.method)