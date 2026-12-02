# Proposal

## Hypothesis

Adding VIX to historical SPY return and volatility features improves five-session volatility forecasts and portfolio risk control after transaction costs compared with using historical information alone.

We will forecast the standard deviation of SPY daily returns over the next five trading sessions, expressed as an annualized percentage. We will compare a trailing 20-session volatility baseline, a regression using historical features, and the same regression with VIX added.

## Data

We will use daily SPY prices and daily VIX observations for 2010–2025. Each observation is a trading date with price and volatility-index information. We expect approximately 4,000 matched daily observations before removing missing values and constructing features; the exact sample size will be documented after downloading.

These are historical market observations collected by the providers, not experimental data. Features will include lagged returns, trailing 5-, 10-, and 20-session volatility, and VIX levels and changes. Training will use 2010–2019, validation 2020–2022, and final testing 2023–2025. Outcomes crossing split boundaries will be excluded.

Five-session realized volatility is a noisy measure of underlying risk. VIX reflects approximately 30-day option-implied volatility, so its horizon and interpretation differ from our target. The allocation decision also depends on returns, execution timing, and costs, which volatility alone does not predict.


## Decision affected by the model

A hypothetical investor managing $10,000 will adjust the allocation between SPY and cash every five trading sessions, targeting 10% annualized portfolio volatility without borrowing or short selling. The SPY allocation fraction will equal the smaller of 1 and 0.10 divided by forecast annualized volatility expressed as a decimal.

Forecasts will use information available before execution at the next session's open. Evaluation will align with the holding period and include transaction costs. Comparisons will include buy-and-hold, a fixed allocation, and forecast-based allocations.

For this risk-control objective, underestimating volatility is the more costly mistake because it can cause excessive exposure and risk-target breaches. Overestimating volatility can leave too much capital in cash and sacrifice gains. We will assess both consequences using risk-target tracking, drawdown, net returns, and a stated risk-adjusted utility measure.