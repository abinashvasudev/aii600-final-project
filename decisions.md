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



\## 2026-12-02: Use chronological splits and exclude overlapping outcomes



Decision. Use forecast dates in 2010–2019 for training, 2020–2022 for validation, and 2023–2025 for final testing. Exclude training observations whose target window reaches January 1, 2020 or later, and validation observations whose target window reaches January 1, 2023 or later.



Why. The project predicts future market conditions, so evaluation must preserve time order. Each target uses five subsequent trading-session returns. Excluding targets that cross boundaries prevents training outcomes from overlapping the validation period and validation outcomes from overlapping the test period. The resulting samples contain 2,491 training, 751 validation, and 747 test observations; 10 boundary observations were excluded. No random split or random seed was used.



Alternative. A random split was rejected because neighboring observations have overlapping future-return windows and would not represent forecasting a later period.



Revisit. Recalculate the boundary exclusions if the forecast horizon or date ranges change. Do not change the split based on final test performance.



\## 2026-12-02: Revise volatility inputs and retain the VIX model for evaluation



Decision. Log-transform the 5-, 10-, and 20-session historical volatility inputs when predicting log future volatility. Model B adds log VIX level and the untransformed daily change in VIX on the decimal scale. Keep recent returns untransformed. Retain the baseline, revised Model A, and Model B for subsequent evaluation.



Why. The initial Model A produced extreme forecasts when validation volatility exceeded its training range. Logging historical volatility inputs reduced validation MAE from 22.211 to 8.174 percentage points. Adding VIX reduced MAE further to 7.517 and RMSE to 12.960. Model B beat the baseline on both measures in each validation year, although Model A had slightly lower MAE in 2021.



Alternative. We rejected retaining raw volatility inputs in the log-target regression because of unstable extrapolation. We did not remove extreme observations or impose a forecast cap to improve validation scores.



Revisit. Model B still substantially overpredicted during March 2020 and underpredicted on average in 2022. Evaluate residuals, prediction uncertainty, and portfolio consequences before making a final recommendation. Validation results informed model development and are not an unbiased final performance estimate. Test outcomes remain unused.



\## 2026-12-02: Check regression parameter recovery using simulated data



Decision. Test the log-linear regression procedure using 5,000 synthetic observations, eight independent standard-normal features, known coefficients, and independent normal log-scale errors with standard deviation 0.30.



Why. A controlled simulation allows comparison of estimated parameters with known values. Using random seed 600, the largest absolute parameter estimation error was approximately 0.0044. The procedure recovered the specified relationship closely in this experiment.



Alternative. Checking only real-data prediction errors would not establish whether the fitting procedure can recover a known relationship.



Revisit. This experiment does not reproduce correlated market features, overlapping targets, or changing market conditions. It supports implementation correctness under idealized assumptions, not the adequacy of the model for actual markets. Additional simulation would be needed to study those effects.



\## 2026-12-02: Freeze the experiment before final testing



Decision. Evaluate the existing training-fitted models on the untouched 2023–2025 test period without further tuning or refitting.



Compare the trailing 20-session volatility baseline, revised Model A with log-volatility inputs, and Model B with VIX. Keep the existing training-residual prediction-interval method for Model B.



For portfolio evaluation, retain the 10% annualized volatility target, 0–100% SPY allocation, five-session rebalancing, next-open execution, 5-basis-point one-way trading costs, zero cash interest, and $10,000 initial capital. Include buy-and-hold and the fixed allocation determined from training data. Use complete holding periods within the test window.



Why. Validation showed that Model B improved forecast accuracy but did not improve portfolio outcomes. Further exploratory tuning is unnecessary to answer the research question. The final test will assess whether these findings extend to a later period.



Evaluation. Report forecast MAE, RMSE, bias, and Model B interval coverage. For portfolios, report net final value, annualized return, realized volatility relative to the 10% target, maximum drawdown, trading costs, and certainty-equivalent return with risk aversion 3.



Judge risk control separately from utility: a strategy can have higher utility while exceeding the intended volatility target. Do not claim that forecast accuracy alone establishes decision value.



Alternative. Refitting on training plus validation data was considered. Retaining the existing fitted models keeps the final evaluation aligned with the experiment already developed and avoids additional choices.



Revisit. Correct implementation errors if discovered and document them. Do not change models or settings in response to disappointing test results.



## 2026-12-02: Final test results and risk-control recommendation

Decision. Prefer the trailing 20-session volatility baseline for proximity to the 10% annualized risk target and lower observed drawdown among the tested strategies. Do not adopt the VIX model on the basis of its small forecast-accuracy advantage.



Why. On 747 final-test forecast dates, Model B MAE was 4.399 pp versus 4.442 for Model A and 5.540 for the baseline. In 150 five-session holdings, final values were $15,747.039, $15,885.824 and $15,215.941, respectively. The baseline had 10.518% volatility and 12.539% maximum drawdown; Model B had 11.729% and 13.662%. Model B did not improve allocation outcomes over Model A. Buy-and-hold had higher return and utility but exceeded the intended risk target substantially.



Alternative. Choosing the lowest forecast MAE alone, or choosing the largest final wealth without regard to the specified risk objective, was rejected. The baseline is not claimed to maximize the gamma=3 utility score.



Revisit. Results are specific to this asset, period and rule. Future independently specified evaluations could change the recommendation; the current test is not retuned.



## 2026-12-02: Complete reproducibility and required reporting

Decision. Preserve the recorded CSV snapshot using the author-supplied SHA-256 hashes. Separate retrieval from analysis; load and verify files without overwriting them. Verify rather than regenerate pinned environment files. Add model and decision equations, the layer diagram, source documentation, and the five-slide source. Extend the existing training-residual interval method to the final baseline and Model A, and compare the existing simulation with real training residuals descriptively.



Why. These are checklist/reporting completions after inspecting final test results, not a prospective additional hypothesis test. They alter no fitted point forecasts, allocations, model-selection settings or final recommendation. New cells require local execution before they are marked complete. Source hashes were obtained from the author's computer; raw files were not supplied for a fresh execution here.



Alternative. Re-downloading and silently accepting revised adjusted prices, resetting hashes automatically, or treating a syntax check as a completed rerun were rejected.



Revisit. If a clean run differs, stop and diagnose environment, inputs or implementation. Document any correction; do not tune against the final test. The rendering and push checks remain pending until completed on the author's computer.

## 

## 

