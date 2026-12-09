# TDA Market Signals
### Do topological signals warn of market crashes? A replication and stress test of Gidea & Katz (2018)

> A partial replication: the early-warning signal before Lehman (2008) holds up; the one before the Dot-com peak
> (2000) does not, under any variant tested; and neither the topological nor the classical indicators warn of COVID (2020).

---

## Results at a glance

Trend strength (Kendall's τ) of each indicator over the 250 trading days before each crash. τ near +1 means a steady
rise (a warning); near 0 or negative means no warning.

| Indicator | Dot-com (2000-03-10) | Lehman (2008-09-15) | COVID (2020-02-19) |
|---|---|---|---|
| Gidea & Katz (2018), spectral density of the norms | 0.89 | 1.00 | — |
| **This repo:** spectral density of the L¹ / L² norm | -0.31 / -0.46 | **0.89 / 0.94** | -0.13 / -0.05 |
| **This repo:** variance of the L¹ / L² norm | -0.22 / -0.41 | **0.89 / 0.91** | 0.40 / 0.41 |
| Realized volatility (21 days) | 0.13 | 0.12 | -0.09 |
| GARCH(1,1) volatility | 0.08 | 0.09 | -0.11 |

- **Lehman replicates**, and the topological indicators clearly beat classical volatility there.
- **Dot-com does not replicate**: τ stays negative for every data period, return scaling, window size and
  frequency band tested (notebook 05).
- **COVID**, an exogenous shock, is not anticipated by any indicator, topological or classical.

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
   scaling, window size, frequency band).

---

## Repository Structure

```
tda-market-signals/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── 01_market_data.ipynb             ← download and log-returns
│   ├── 02_topological_transitions.ipynb ← sliding windows and persistence diagrams
│   ├── 03_early_warning_signal.ipynb    ← landscape norms, indicators, Kendall's τ
│   ├── 04_classical_benchmarks.ipynb    ← realized volatility and GARCH(1,1)
│   └── 05_replication_check.ipynb       ← robustness of the result to open choices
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

---

## Limitations and next steps

- Three crashes are too few for statistical significance; the τ values describe these episodes, not a general law.
- No false-positive analysis yet: how often does the signal rise in calm periods with no crash after it?
  (Next step: the distribution of τ over all 250-day windows, and surrogate-data null models as in Guttal et al.)
- GARCH(1,1) is fitted on the full sample (slight look-ahead advantage, flagged in notebook 04).
- Yahoo Finance has no DJIA before 1992, so the paper's 1987 start date cannot be reproduced exactly.

---

## References

- Gidea & Katz (2018) — *Topological Data Analysis of Financial Time Series: Landscapes of Crashes* — [arxiv.org/abs/1703.04385](https://arxiv.org/abs/1703.04385)
- Guttal, Raghavendra, Goel & Hoarau (2016) — *Lack of Critical Slowing Down Suggests that Financial Meltdowns Are Not Critical Transitions, yet Rising Variability Could Signal Systemic Risk* — [doi:10.1371/journal.pone.0144198](https://doi.org/10.1371/journal.pone.0144198)

---

## Author

**Gabriel Miranda Gámez** ([TDA-Gabo](https://github.com/TDA-Gabo))
*You may not see the data, but you can always describe its shape.*
