"""
Sample-size simulation for the REVISED (within-subjects) design of the Weld
agent-scope study -- Section V-B and Table III of WELD_SANER_RR_STAGE1.tex.

The original between-subjects calculation is kept in sensitivity.py (it backs
WELD_TOSEM_PAPER.tex and the original Stage 1 submission).

Design simulated
----------------
  * N participants; each completes three condition blocks (C1, C2, C3) in a
    Williams-balanced order (period 1..3).
  * Each block contains two H1 tasks: one cross-surface task and one conflict
    task (task kind enters the model as a fixed effect).
  * Task time is log-normal:
        log T_ijk = mu + kind_k + period_effect + u_i + b_i * [cond != C1]
                    + beta_cond + e_ijk
        u_i  ~ N(0, icc * sigma^2)          person speed (absorbed by strata)
        b_i  ~ N(0, tau^2)                  person-specific scope benefit
        e_ijk~ N(0, (1-icc) * sigma^2)      task-to-task noise
    C3 is a fraction `reduction` faster than C1 (beta = log(1 - reduction));
    C2 lies half-way on the log scale.
  * A submission is correct with probability p_correct (equal across
    conditions under the alternative); incorrect submissions are censored at
    the time they end. Tasks still open at the cap (600 s) are censored at the
    cap.
  * Analysis = the registered confirmatory model: Cox proportional hazards on
    time to a correct completion, stratified by participant, with condition,
    period, and task kind as fixed effects. H1 = Wald test of the C3-vs-C1
    coefficient, two-sided alpha = 0.05.

Run:  python sensitivity_within.py            (central table + sensitivity grid)
      python sensitivity_within.py --quick    (fewer replications)
"""

from __future__ import annotations

import argparse
import itertools
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

ALPHA = 0.05
MEDIAN_S = 300.0  # ~5-minute coordination task
CAP_S = 600.0  # per-task time cap
SESOI = 0.20  # smallest effect of interest: 20% shorter time to correct completion

# Williams design for three treatments: six sequences, each condition appears
# once per period and precedes every other condition equally often.
WILLIAMS_3 = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]

CENTRAL = dict(sigma=0.5, icc=0.5, tau=0.15, p_correct=0.8)


def simulate_dataset(n: int, reduction: float, sigma: float, icc: float,
                     tau: float, p_correct: float, rng: np.random.Generator
                     ) -> pd.DataFrame:
    s_u = np.sqrt(icc) * sigma
    s_e = np.sqrt(1.0 - icc) * sigma
    beta = np.log(1.0 - reduction)
    cond_shift = np.array([0.0, beta / 2.0, beta])
    period_shift = np.array([0.0, -0.05, -0.10])  # modest practice effect
    kind_shift = np.array([0.0, 0.15])  # conflict tasks slightly slower
    mu = np.log(MEDIAN_S)

    rows = []
    for i in range(n):
        order = WILLIAMS_3[i % 6]
        u = rng.normal(0.0, s_u)
        b = rng.normal(0.0, tau)
        for period, cond in enumerate(order):
            for kind in (0, 1):
                log_t = (mu + kind_shift[kind] + period_shift[period] + u
                         + cond_shift[cond] + (b if cond != 0 else 0.0)
                         + rng.normal(0.0, s_e))
                t = float(np.exp(log_t))
                correct = rng.random() < p_correct
                event = int(correct and t <= CAP_S)
                rows.append((i, cond, period, kind, min(t, CAP_S), event))
    df = pd.DataFrame(rows, columns=["pid", "cond", "period", "kind", "time", "event"])
    df["c2"] = (df["cond"] == 1).astype(float)
    df["c3"] = (df["cond"] == 2).astype(float)
    df["p2"] = (df["period"] == 1).astype(float)
    df["p3"] = (df["period"] == 2).astype(float)
    return df[["pid", "time", "event", "c2", "c3", "p2", "p3", "kind"]]


def one_rep(args: tuple) -> bool:
    from statsmodels.duration.hazard_regression import PHReg

    n, reduction, params, seed = args
    rng = np.random.default_rng(seed)
    df = simulate_dataset(n, reduction, rng=rng, **params)
    exog = df[["c2", "c3", "p2", "p3", "kind"]].to_numpy()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            res = PHReg(df["time"].to_numpy(), exog, status=df["event"].to_numpy(),
                        strata=df["pid"].to_numpy(), ties="efron").fit()
        except Exception:  # non-convergence counts as a miss
            return False
    coef, p = res.params[1], res.pvalues[1]
    # C3 faster => higher hazard of correct completion => positive coefficient
    return bool(np.isfinite(p) and p < ALPHA and coef > 0)


def power(n: int, reduction: float, params: dict, reps: int, seed: int,
          pool: ProcessPoolExecutor) -> float:
    seeds = np.random.SeedSequence([seed, n, int(reduction * 1000)]).generate_state(reps)
    hits = list(pool.map(one_rep, [(n, reduction, params, int(s)) for s in seeds],
                         chunksize=max(1, reps // 64)))
    return float(np.mean(hits))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    reps = 400 if args.quick else 2000
    grid_reps = 300 if args.quick else 500

    with ProcessPoolExecutor() as pool:
        print(f"Central assumptions {CENTRAL}, reduction {SESOI:.0%}, {reps} reps")
        print(f"{'N':>4} {'power':>7} {'type I':>7}", flush=True)
        for n in (18, 24, 30, 36, 42, 48, 54, 60):
            pw = power(n, SESOI, CENTRAL, reps, 1, pool)
            t1 = power(n, 0.0, CENTRAL, reps, 2, pool) if n in (30, 42) else float("nan")
            print(f"{n:>4} {pw:7.3f} {t1:7.3f}", flush=True)

        print(f"\nSensitivity grid ({grid_reps} reps): power for {SESOI:.0%} at N")
        hdr = f"{'sigma':>5} {'icc':>4} {'tau':>5} {'pcor':>5} |" + "".join(
            f" N={n:<3}" for n in (30, 36, 42, 48, 60))
        print(hdr)
        for sigma, tau, pc in itertools.product((0.4, 0.5, 0.6), (0.0, 0.15, 0.25), (0.7, 0.9)):
            p = dict(sigma=sigma, icc=0.5, tau=tau, p_correct=pc)
            pws = [power(n, SESOI, p, grid_reps, 3, pool) for n in (30, 36, 42, 48, 60)]
            print(f"{sigma:5.2f} {0.5:4.1f} {tau:5.2f} {pc:5.2f} |"
                  + "".join(f" {x:5.2f}" for x in pws), flush=True)


if __name__ == "__main__":
    main()
