# Decisions

This file is the history of the project. Append an entry when a choice changes the work: the quantity, the data, the split, the model, the loss, or the action. Leave old entries in place. A later entry can reverse an earlier one. If a result depends on a random draw, record the seed under Why. The split entry records the cutoff date, or the seed and the fraction. The pull request that merges the code names this entry.

## YYYY-MM-DD: short title

* Decision. What you chose.
* Why. The evidence.
* Alternative. What you rejected.
* Revisit. What would change the choice.





\## 2026-11-30: Choose volatility forecasting and risk-based allocation



Decision. Forecast SPY volatility over the next five trading sessions and test whether adding VIX improves forecasts and portfolio risk control compared with historical information alone.



Why. This question connects course concepts in regression, uncertainty, model comparison, and decision-making. Daily data sources are available, although download coverage and quality still need verification. Forecasts will inform the allocation between SPY and cash for a hypothetical $10,000 portfolio targeting 10% annualized volatility without leverage.



Alternative. We considered predicting next-day stock-return direction. We chose volatility forecasting because it directly supports our risk-control decision and provides a clear historical-volatility baseline.



Revisit. Reconsider the scope if data quality or access prevents a reproducible analysis. Retain the simpler forecasting approach if adding VIX does not improve held-out forecasts or decision outcomes after costs.





