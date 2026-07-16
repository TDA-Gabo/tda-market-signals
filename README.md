# TDA Market Signals
### Detecting topological transitions in financial markets before they occur

> Markets leave topological fingerprints before they break. This repo reproduces and extends their methodology.

---

## What This Repo Does

Financial markets undergo what are called *topological transitions*. Standard statistics describe how much markets move. TDA describes how they move — detecting the emergence of correlated structure across indices before a crash is visible in prices.

We reproduce and extend **Gidea & Katz (2018)**, the foundational paper on TDA applied to financial markets, then test their methodology with principled parameter selection.

The pipeline:
1. **Establish baseline** — what does calm market topology look like?
2. **Detect transitions** — how does topology change approaching a crisis?
3. **Build early warning signals** — $L^1$/$L^2$ norms of the persistence landscape, plus their rolling spectral density, variance, and lag-1 autocorrelation (500-day windows), following Gidea & Katz (2018) and Guttal et al. (2016); trend strength tested with Kendall's τ over the 250 trading days before each crash
4. **Benchmark** — do the topological indicators add anything over classical volatility measures (realized volatility, GARCH(1,1)) on the same pre-crash windows?

---

## Repository Structure

tda-market-signals/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── 01_market_data.ipynb
│   ├── 02_topological_transitions.ipynb
│   ├── 03_early_warning_signal.ipynb
│   └── 04_classical_benchmarks.ipynb   
├── src/                                 (planned)
│   ├── __init__.py
│   ├── rolling.py       ← rolling window TDA
│   ├── signals.py       ← L² norm, spectral density
│   └── visualization.py ← financial TDA plots
├── data/
└── tests/                               (planned)
    └── test_signals.py

---

## Installation

```bash
git clone https://github.com/TDA-Gabo/tda-market-signals.git
cd tda-market-signals
pip install -r requirements.txt
```

Generated data files (`data/*.csv`, `data/*.pkl`) are not tracked in git — regenerate them by running the notebooks in order:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/01_market_data.ipynb   # writes data/market_returns.csv
jupyter nbconvert --to notebook --execute --inplace notebooks/02_topological_transitions.ipynb   # writes data/persistence_diagrams.pkl
jupyter nbconvert --to notebook --execute --inplace notebooks/03_early_warning_signal.ipynb
```

---

## Roadmap

- [x] Notebook 01: Market Data — data collection
- [x] Notebook 02: Topological transitions — first view of topological transitions
- [x] Notebook 03: Early warning signal — L¹/L² norms, spectral density, variance, ACF, and Kendall's τ trend testing
- [x] Statistical trend testing (Kendall's τ over the 250-day pre-crash window, per Guttal et al.)
- [] Statistical significance testing (surrogate-data null models, per Guttal et al.)
- [x] Notebook 04: Classical benchmarks — realized volatility and GARCH(1,1) vs. the topological indicators over the same pre-crash windows
- [ ] src/ modules
- [ ] tests/

---

## References

- Gidea & Katz (2018) — *Topological Data Analysis of Financial Time Series* — [arxiv.org/abs/1703.04385](https://arxiv.org/abs/1703.04385)
- Guttal, Raghavendra, Goel & Hoarau (2016) — *Lack of Critical Slowing Down Suggests that Financial Meltdowns Are Not Critical Transitions, yet Rising Variability Could Signal Systemic Risk* — [doi:10.1371/journal.pone.0144198](https://doi.org/10.1371/journal.pone.0144198)

---

## Author

**TDA-Gabo**
*You may not see the data, but you can always describe its shape.*