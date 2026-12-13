"""Post hoc robustness of the A7 headline (NOT pre-registered; docs/changes_v2.md, decision log 2026-10-23).

Configurations from 25_a7_run.py (base closure rule 2022, D3, T0.6, N200, K50):
  _split           ensemble allocations also chosen on draws 0-24 (ensH1) and 25-49 (ensH2)
  _a4q0x0.5/_a4q0x2  facility ensembles with no-match odds x0.5 / x2 (30 draws each)
  _openGhotki-Khairpur-Sukkur  no flood closures in the three desert-margin districts
Split-sample: regret of x_A, x_B per half; EVPI out of sample = E_{d in test}[V(x*_d) - V(x_ens,train)], vs
in-sample E_{d in test}[V(x*_d) - V(x_ens,test)]. Other configs: same regret / EVPI definitions as
26_a7_analysis.py, K = 20, objectives cov60 and iso. Intervals: percentile bootstrap over draws (2,000).
Writes results/tables/a7_posthoc_robustness.csv
"""
import numpy as np
import pandas as pd

from _common import DATA, TABLES, SEED, log_env

log_env(__file__)
rng = np.random.default_rng(SEED)
BASE = "2022_D3_T0.6_N200_K50"
VAL = {"cov60": ("cov60", "cov60_dedup", 1), "iso": ("iso_rhai", "iso_dedup", -1)}
K = 20


def boot_ratio(num, den):
    b = []
    for _ in range(2000):
        s = rng.integers(0, len(num), len(num))
        b.append(num[s].mean() / den[s].mean() if den[s].mean() else np.nan)
    return np.nanpercentile(b, [2.5, 97.5])


def boot_mean(x):
    return np.nanpercentile([x[rng.integers(0, len(x), len(x))].mean() for _ in range(2000)], [2.5, 97.5])


def block(V, obj, draws, allocs, label, ens_label=None):
    col, abscol, sign = VAL[obj]
    v = V[V.objective == obj]

    def get(alloc, c, k=K):
        x = v[(v.alloc == alloc) & (v.K == k)].set_index("state")[c]
        return sign * x.loc[draws].to_numpy(float)
    opt, empty = get("opt", col), get("opt", col, 0)
    ach = opt - empty
    opt_a, empty_a = get("opt", abscol), get("opt", abscol, 0)
    rows = [{"analysis": label, "objective": obj, "K": K, "n_draws": len(draws), "alloc": "achievable",
             "abs_mean": (opt_a - empty_a).mean(), "abs_lo95": boot_mean(opt_a - empty_a)[0],
             "abs_hi95": boot_mean(opt_a - empty_a)[1]}]
    for name, alloc in allocs:
        sh, sha = opt - get(alloc, col), opt_a - get(alloc, abscol)
        lo, hi = boot_ratio(sh, ach)
        alo, ahi = boot_mean(sha)
        rows.append({"analysis": label, "objective": obj, "K": K, "n_draws": len(draws), "alloc": name,
                     "share_of_achievable": sh.mean() / ach.mean(), "share_lo95": lo, "share_hi95": hi,
                     "abs_mean": sha.mean(), "abs_lo95": alo, "abs_hi95": ahi})
    return rows


rows = []
# ---- split sample -------------------------------------------------------------------------------
V = pd.read_parquet(DATA / "a7" / f"{BASE}_split" / "values.parquet")
DR = sorted(s for s in V.state.unique() if s.startswith("d"))
H1, H2 = DR[:len(DR) // 2], DR[len(DR) // 2:]
for obj in VAL:
    rows += block(V, obj, DR, [("A", "A"), ("B", "B"), ("EVPI", "ens")], "split: all draws (reproduces base)")
    rows += block(V, obj, H1, [("A", "A"), ("B", "B"), ("EVPI_in_sample", "ensH1"), ("EVPI_out_of_sample", "ensH2")],
                  "split: test half 1 (draws 0-24)")
    rows += block(V, obj, H2, [("A", "A"), ("B", "B"), ("EVPI_in_sample", "ensH2"), ("EVPI_out_of_sample", "ensH1")],
                  "split: test half 2 (draws 25-49)")
# ---- other configurations -----------------------------------------------------------------------
for suffix, label in (("", "base (pre-registered)"), ("_a4q0x0.5", "no-match odds x0.5"), ("_a4q0x2", "no-match odds x2"),
                      ("_openGhotki-Khairpur-Sukkur", "desert margin open (Khairpur, Sukkur, Ghotki)")):
    V = pd.read_parquet(DATA / "a7" / f"{BASE}{suffix}" / "values.parquet")
    DR = sorted(s for s in V.state.unique() if s.startswith("d"))
    for obj in VAL:
        rows += block(V, obj, DR, [("A", "A"), ("B", "B"), ("EVPI", "ens")], label)
OUT = pd.DataFrame(rows)
OUT.to_csv(TABLES / "a7_posthoc_robustness.csv", index=False)
pd.set_option("display.width", 250)
print(OUT.round(4).to_string(index=False))
