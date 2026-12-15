"""
Generated with planet express
Top up cleaned_filtered_data.csv so that every plausible combination of the five
features has >= N_TARGET rows of GHG_sum_em_m2a.

scope    : physically plausible combinations only; real rows are never dropped
target   : only top up cells that fall short of N_TARGET
zero     : bldg_floors_* == 0 is a genuine category
sampling : conditional resampling from the real data + jitter, with a
           hierarchical back-off for sparse / empty cells

Outputs
  ghg_synthetic_topped_up.csv  real + synthetic rows, with provenance columns
  ghg_cell_coverage.csv        per-combination real/synthetic counts + pool level
"""
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

# ------------------------------- CONFIG -------------------------------
DATA = Path.cwd().resolve() / "data" / "processed" / "cleaned_filtered_data.csv"
OUT = Path("ghg_synthetic_topped_up.csv")
COVERAGE_OUT = Path("ghg_cell_coverage.csv")

N_TARGET = 20          # rows required per combination
SEED = 17
JITTER_SD_FRAC = 0.35  # jitter sd = frac * pooled sd of the donor rows
JITTER_SD_MIN = 0.30   # absolute floor for the jitter sd
CLIP_MARGIN = 0.10     # clip synthetic draws to real_range +/- margin
MIN_POOL = 5           # min donor rows for a back-off pool to be usable
ROUND_DP = 2

FLOORS_AG, FLOORS_BG = "bldg_floors_ag", "bldg_floors_bg"
ROOF, USE, STRUCT = "bldg_roof_type", "use_type", "struct_type"
TARGET = "GHG_sum_em_m2a"

NUMS = [FLOORS_AG, FLOORS_BG]
FEATS = [FLOORS_AG, FLOORS_BG, ROOF, USE, STRUCT]

# ordered by how strongly each feature drives the target (strongest first)
# -> back-off drops from the END of the reversed list, i.e. weakest first
BACKOFF = [USE, STRUCT, ROOF, FLOORS_AG, FLOORS_BG]

# --------------------------- PLAUSIBILITY -----------------------------
# Edit these rules to change the combination space.
def plausible(row) -> bool:
    if row[USE] in ("Multi-family house", "Non-residential") and row[FLOORS_AG] == 0:
        return False  # a multi-storey building needs >= 1 floor above ground
    if row[FLOORS_AG] == 0 and row[FLOORS_BG] == 1:
        return False  # basement, but no above-ground storeys
    return True

# ------------------------------ LOADING -------------------------------
def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df.columns = [c.strip() for c in df.columns]
    df = df[FEATS + [TARGET]].copy()
    for c in NUMS:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")
    df = df.dropna().reset_index(drop=True)
    df["cell"] = df[FEATS].astype(str).agg("|".join, axis=1)
    return df

def combo_space(df: pd.DataFrame) -> pd.DataFrame:
    """Full cartesian product of the observed feature values, + plausibility flag."""
    vals = {c: sorted(df[c].unique()) for c in FEATS}
    rows = [dict(zip(FEATS, t)) for t in product(*[vals[c] for c in FEATS])]
    space = pd.DataFrame(rows)
    space["cell"] = space[FEATS].astype(str).agg("|".join, axis=1)
    space["plausible"] = [plausible(r) for _, r in space.iterrows()]
    return space

# ---------------------------- BACK-OFF POOL ---------------------------
def pool_for(df: pd.DataFrame, cell: str, key2val: dict):
    """Donor values for a cell: exact match, else drop the weakest features one by one."""
    exact = df.loc[df["cell"] == cell, TARGET].to_numpy()
    if exact.size:
        return exact, 0, FEATS.copy()

    keep = FEATS.copy()
    for level, feat in enumerate(reversed(BACKOFF), start=1):
        keep.remove(feat)
        mask = np.ones(len(df), dtype=bool)
        for f in keep:
            mask &= df[f].astype(str).to_numpy() == str(key2val[f])
        vals = df.loc[mask, TARGET].to_numpy()
        if vals.size >= MIN_POOL:
            return vals, level, keep

    return df[TARGET].to_numpy(), len(BACKOFF), ["<global>"]

# ------------------------------ SAMPLING ------------------------------
def synth_for_cell(vals: np.ndarray, n: int, lo: float, hi: float,
                   rng: np.random.Generator) -> np.ndarray:
    """Resample donor values with Gaussian jitter, clipped to the real range."""
    sd = JITTER_SD_MIN if vals.size < 2 else max(
        JITTER_SD_FRAC * np.std(vals, ddof=1), JITTER_SD_MIN
    )
    draws = rng.choice(vals, size=n, replace=True) + rng.normal(0.0, sd, n)
    return np.clip(draws, lo, hi)

# -------------------------------- MAIN --------------------------------
def build(n_target: int = N_TARGET, seed: int = SEED):
    rng = np.random.default_rng(seed)
    df = load()
    space = combo_space(df)

    real_counts = df.groupby("cell")[TARGET].size().to_dict()
    lo = df[TARGET].min() - CLIP_MARGIN
    hi = df[TARGET].max() + CLIP_MARGIN

    synth_rows, coverage = [], []

    for _, r in space.iterrows():
        cell, pl = r["cell"], bool(r["plausible"])
        n_real = int(real_counts.get(cell, 0))
        need = max(0, n_target - n_real) if pl else 0
        level, pool_n = np.nan, 0

        if pl and need > 0:
            vals, level, _ = pool_for(df, cell, r.to_dict())
            pool_n = int(vals.size)
            for v in synth_for_cell(vals, need, lo, hi, rng):
                synth_rows.append(
                    {**{f: r[f] for f in FEATS},
                     TARGET: round(float(v), ROUND_DP),
                     "source": "synthetic",
                     "pool_level": int(level),
                     "extrapolated": n_real == 0}
                )

        coverage.append(
            {**{f: r[f] for f in FEATS}, "n_real": n_real, "n_synth": need,
             "n_total": n_real + need, "plausible": pl,
             "pool_level": level, "donor_rows": pool_n,
             "extrapolated": pl and n_real == 0}
        )

    real = df[FEATS + [TARGET]].copy()
    real["source"], real["pool_level"], real["extrapolated"] = "real", 0, False

    out = pd.concat([real, pd.DataFrame(synth_rows)], ignore_index=True)
    out = out[FEATS + [TARGET, "source", "pool_level", "extrapolated"]]
    cov = pd.DataFrame(coverage)

    out.to_csv(OUT, index=False)
    cov.to_csv(COVERAGE_OUT, index=False)

    # ------------------------------ REPORT ------------------------------
    print(f"real rows                : {len(real)}")
    print(f"synthetic rows generated : {len(synth_rows)}")
    print(f"plausible combinations   : {int(cov['plausible'].sum())} / {len(cov)}")
    print(f"combinations topped up   : {int((cov['n_synth'] > 0).sum())}")
    print(f"combinations already >= {n_target}: {int((cov['n_real'] >= n_target).sum())}")
    print(f"combinations extrapolated (0 real rows): {int(cov['extrapolated'].sum())}")
    print("\ndistinct real rows per combination:")
    print(cov["n_real"].value_counts().sort_index().to_string())
    print("\nsynthetic rows by back-off level:")
    print(cov.groupby("pool_level")["n_synth"].sum().to_string())
    return out, cov

# ---------------------------- PROBABILITY -----------------------------
def p_above(df: pd.DataFrame, combo: dict, threshold: float,
            method: str = "empirical") -> float:
    """P(GHG_sum_em_m2a > threshold) for one feature combination.

    method="empirical"  -> share of rows in the cell above the threshold (5% steps at n=20)
    method="lognormal"  -> MLE lognormal fit per cell (smooth, better for a probability surface)
    """
    sub = df
    for k, v in combo.items():
        sub = sub[sub[k].astype(str) == str(v)]
    x = sub[TARGET].to_numpy()
    if x.size == 0:
        return float("nan")
    if method == "empirical":
        return float((x > threshold).mean())

    lx = np.log(x)
    mu, sg = float(lx.mean()), float(lx.std(ddof=1))
    if sg == 0:
        return float(x[0] > threshold)
    from math import erf, sqrt
    z = (np.log(threshold) - mu) / (sg * sqrt(2))
    return float(0.5 * (1.0 - erf(z)))

# ----------------------------- VALIDATION -----------------------------
def validate(df: pd.DataFrame, n_target: int = N_TARGET, n_boot: int = 200,
             seed: int = SEED) -> pd.DataFrame:
    """Honesty check: for cells with plenty of REAL data, hold out n_target real rows,
    rebuild the cell from the remaining real rows only, and compare P(>t) estimates."""
    rng = np.random.default_rng(seed)
    grid = np.quantile(df[TARGET], [0.25, 0.50, 0.75, 0.90])
    rows = []
    for cell, g in df.groupby("cell"):
        g = g[g["source"] == "real"] if "source" in g else g
        if len(g) < 2 * n_target:
            continue
        x = g[TARGET].to_numpy()
        for t in grid:
            diffs = []
            for _ in range(n_boot):
                idx = rng.permutation(len(x))
                held, rest = x[idx[:n_target]], x[idx[n_target:]]
                diffs.append((rest > t).mean() - (held > t).mean())
            rows.append({"cell": cell, "threshold": round(float(t), 2),
                         "mean_bias": round(float(np.mean(diffs)), 4),
                         "p95_abs_abs": round(float(np.percentile(np.abs(diffs), 95)), 4)})
    return pd.DataFrame(rows)

if __name__ == "__main__":
    topped, coverage = build()

    demo = {"bldg_floors_ag": 2.0, "bldg_floors_bg": 0.0, "bldg_roof_type": "Flat roof",
            "use_type": "Non-residential", "struct_type": "Concrete"}
    for t in (15.0, 20.0, 25.0, 30.0):
        print(f"P(GHG > {t:>4}) = {p_above(topped, demo, t, 'lognormal'):.3f}  "
              f"(empirical {p_above(topped, demo, t):.3f})")