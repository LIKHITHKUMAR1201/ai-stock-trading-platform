# Predictive ML validation plan

No trained prediction model is included in this starter. A real model should:
1. Define prediction horizon and target (e.g. probability of positive net return over next N bars).
2. Build point-in-time features only; prevent look-ahead and survivorship bias.
3. Split data chronologically and use walk-forward validation.
4. Include brokerage, taxes, bid/ask spread, slippage, gaps and liquidity constraints.
5. Report calibration, precision/recall, drawdown, turnover, net expectancy and benchmark comparison.
6. Compare with simple baselines and reject models that do not outperform after costs.
7. Run paper forward tests before any human-approved live deployment.
8. Version and log model/data; never auto-deploy a newly trained model to live trading.
