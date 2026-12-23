# Market Risk Journal

**Problem.** Most retail forex/crypto losses are position-sizing losses, not prediction losses. I built the discipline layer first: decide the loss before entry, journal whether the plan was followed, measure in R-multiples.

**Paper/demo only.** No live orders, no signals, no financial advice, no promised returns. Study tooling.

## Run

```bash
python3 journal.py
```

- `position_size(account, risk_pct, entry, stop)` — units so a stop-out costs exactly your chosen %
- `PaperTrade` + `r_multiple()` — result measured against initial risk
- `summarise()` — closed count, win rate, total R (paper)

## Roadmap

- CSV import + equity-curve plot for paper trades
- Backtesting notebook structure (data → strategy → costs → report), demo data only
- Risk dashboard: drawdown, exposure by symbol, rule-break log

Kshitij Sharma · [GitHub](https://github.com/XitizKafley)
