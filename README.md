# TDA Market Signals
### Do topological signals warn of market crashes? A replication and stress test of Gidea & Katz (2018)

> The paper's result replicates once its method is reproduced exactly, including a detrending step taken from the code
> of Guttal et al. (2016). But the same signal is also high before COVID (2020) and on about one trading day in five,
> so as a crash predictor it has a high false-positive rate.

---

## Results at a glance

Trend strength (Kendall's τ) of each indicator over the 250 trading days before each crash. τ near +1 means a steady
rise (a warning); near 0 or negative means no warning.

| Indicator | Dot-com (2000-03-10) | Lehman (2008-09-15) | COVID (2020-02-19) |
|---|---|---|---|
| Gidea & Katz (2018), spectral density of the norms | 0.89 | 1.00 | — |
| **This repo, detrended as in Guttal et al.:** spectral density of the L¹ / L² norm | **0.99 / 0.99** | **0.98 / 0.98** | 0.85 / 0.74 |
| **This repo:** spectral density of the L¹ / L² norm | -0.31 / -0.46 | **0.89 / 0.94** | -0.13 / -0.05 |
| **This repo:** variance of the L¹ / L² norm | -0.22 / -0.41 | **0.89 / 0.91** | 0.40 / 0.41 |
| Realized volatility (21 days) | 0.13 | 0.12 | -0.09 |
| GARCH(1,1) volatility | 0.08 | 0.09 | -0.11 |

- **Lehman replicates** in every setup, and the topological indicators clearly beat classical volatility there.
- **Dot-com replicates only with detrending.** Computed directly on the norms, τ stays negative for every data period,
  return scaling, window size and frequency band tested. Gidea & Katz say they follow Guttal et al., whose R code
  first removes a 25-day moving-average trend; with that step τ ≈ 0.99, robust to the smoothing and window choices
  (notebook 05).
- **The detrended signal is not specific.** It is also high before COVID, an exogenous shock, and τ ≥ 0.9 on about 20%
  of all trading days from 1998 to 2021. Against Guttal et al.'s own historical null model, none of the three crash
  values is significant at 5%. Classical volatility does not anticipate COVID either.

---

## What the signal measures

Read from the inside out, a high τ means that **bursts of disorder between the four indices have been accumulating
over the last year**, more than in the two years before:

1. The **landscape norm** measures how much loop structure the last 50 days of returns have in ℝ⁴. It grows with the
   size of the moves and with how out of step the indices are, so it is related to volatility but is not the same thing.
2. **Detrending** keeps only the fast jumps of the norm.
3. The **500-day variance / low-frequency power** measures how large those jumps have been over two years. Once a stress
   episode enters the window, it keeps the indicator high for up to two years.
4. **Kendall's τ** asks whether that has been rising over the last year.

It is a slow, long-memory description of building turbulence, not a forecast. On days with τ ≥ 0.9 the S&P 500 is
more volatile (about 21% against 15% annualized), but the link is weak (rank correlation ≈ 0.24), a third of those days
have below-median volatility, and volatility over the next 60 days does not rise. Before COVID, for example, τ was
high because the sell-offs of 2018 were inside the window, not because the pandemic was foreseeable.

---

## What This Repo Does

Standard statistics describe *how much* markets move. Topological data analysis (TDA) describes the *shape* of the
joint movement of several indices. Gidea & Katz (2018) proposed that this shape changes in a measurable way before
crashes. This repo reproduces their method, extends it, and checks how robust the result is.

1. **Market data** — daily log-returns of the S&P 500, NASDAQ, DJIA and Russell 2000 (1994–2021).
2. **Topology** — a 50-day sliding window turns the returns into point clouds in ℝ⁴; Vietoris–Rips persistent
   homology (H1, loops) is computed for each of the 7,000 windows.
3. **Early-warning indicators** — L¹/L² norms of the persistence landscape, and their rolling (500-day) spectral
   density at low frequencies, variance and lag-1 autocorrelation (Gidea & Katz 2018; Guttal et al. 2016); trend
   tested with Kendall's τ over the 250 days before each crash.
4. **Benchmark** — the same test on realized volatility and GARCH(1,1): does the topology add anything?
5. **Replication check** — the pre-crash test re-run under the choices the paper leaves open (data period, return
   scaling, window size, frequency band), then with an exact Python port of Guttal et al.'s R pipeline, and a
   false-positive test over every trading day.

---

## Repository Structure

```
tda-market-signals/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── crash_calendar.py               ← shared event dates for notebooks 03–05
│   ├── 01_market_data.ipynb             ← download and log-returns
│   ├── 02_topological_transitions.ipynb ← sliding windows and persistence diagrams
│   ├── 03_early_warning_signal.ipynb    ← landscape norms, indicators, Kendall's τ
│   ├── 04_classical_benchmarks.ipynb    ← realized volatility and GARCH(1,1)
│   └── 05_replication_check.ipynb       ← open choices, Guttal et al.'s detrending, false positives
└── data/                                ← generated, not tracked in git
```

---

## Installation

```bash
git clone https://github.com/TDA-Gabo/tda-market-signals.git
cd tda-market-signals
pip install -r requirements.txt
```

Generated data files (`data/*.csv`, `data/*.pkl`) are not tracked in git — regenerate them by running the notebooks
in order:

```bash
for n in 01_market_data 02_topological_transitions 03_early_warning_signal 04_classical_benchmarks 05_replication_check; do
  jupyter nbconvert --to notebook --execute --inplace notebooks/$n.ipynb
done
```

---

## Correction log

- **December 2026 — landscape norms.** Earlier versions computed the norms with `np.linalg.norm(landscape, ord=p)`,
  which on a 2-D array is a matrix norm, not the L^p norm of the landscape. The L² series was almost unaffected; the
  L¹ series changed (for Lehman, the τ of its spectral density moved from 0.52 to 0.89, close to the paper's 1.00).
  Notebook 03 now checks the norms against the exact L¹ computed from the diagrams.
- **December 2026 — detrending.** Earlier versions reported that Dot-com does not replicate. The missing step was the
  detrending in Guttal et al.'s code, which the paper follows; notebook 05 now ports that pipeline (checked against R
  to four decimals) and adds a false-positive test.

---

## Limitations and next steps

- Three crashes are too few for statistical significance; the τ values describe these episodes, not a general law.
- The false-positive test uses the historical null only. Next steps: Guttal et al.'s surrogate-data null models, and an
  evaluation as a classifier (share of high-τ episodes followed by a drawdown within a fixed horizon).
- GARCH(1,1) is fitted on the full sample (slight look-ahead advantage, flagged in notebook 04).
- Yahoo Finance has no DJIA before 1992, so the paper's 1987 start date cannot be reproduced exactly.

---

## References

- Gidea & Katz (2018) — *Topological Data Analysis of Financial Time Series: Landscapes of Crashes* — [arxiv.org/abs/1703.04385](https://arxiv.org/abs/1703.04385)
- Guttal, Raghavendra, Goel & Hoarau (2016) — *Lack of Critical Slowing Down Suggests that Financial Meltdowns Are Not Critical Transitions, yet Rising Variability Could Signal Systemic Risk* — [doi:10.1371/journal.pone.0144198](https://doi.org/10.1371/journal.pone.0144198) — code: [tee-lab/indicators-financial-meltdowns](https://github.com/tee-lab/indicators-financial-meltdowns)

---

## Author

**Gabriel Miranda Gámez** ([TDA-Gabo](https://github.com/TDA-Gabo))
*You may not see the data, but you can always describe its shape.*
