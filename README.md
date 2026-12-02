# Does VIX improve volatility forecasts and portfolio risk control?

AII 600 final project — daily SPY and VIX, 2010–2025.

## Who

Abinash Vasudevan — GitHub: [abinashvasudev](https://github.com/abinashvasudev).
This submission is organized as an individual project

## Question and decision

Does adding VIX improve next-five-session volatility forecasts and the allocation between SPY and cash? A hypothetical $10,000 portfolio targets 10% annualized volatility, without leverage. It trades every five sessions at the next open, with 5-basis-point one-way costs and zero interest on cash.



## Frozen final-test findings

Models were fit on 2010–2019, developed on 2020–2022, and tested without refitting on 2023–2025. The final forecast sample has 747 rows. The investment evaluation has 150 five-session periods, 2023-01-04 through 2025-12-31.



|Strategy|Forecast MAE (pp)|Final value ($)|Volatility (%)|Maximum drawdown (%)|
|-|-:|-:|-:|-:|
|Historical baseline|5.540|15,215.941|10.518|12.539|
|Model A: historical features|4.442|15,885.824|11.723|13.586|
|Model B: historical features + VIX|4.399|15,747.039|11.729|13.662|



VIX gives approximately 1% lower MAE than Model A but $138.79 less final wealth. This is not evidence of a useful incremental allocation improvement. For closeness to the 10% risk target and lower observed drawdown, prefer the simple baseline. This is not a maximum-return or maximum-utility recommendation: buy-and-hold had higher returns and utility in the test period, with substantially more risk.



## Reproduce

1. Use Python 3.13.5 and the exact versions in `requirements.txt`.
2. Preserve the three original CSVs in `data/`; see `data/README.md` for source retrieval and hashes. Do not overwrite the original snapshot.
3. Open `analysis.ipynb` from the project root in the matching Jupyter kernel.
4. Restart the kernel and run all cells. The notebook verifies environment and data hashes before modeling. Save the notebook with all outputs.
5. Confirm the final tables still agree with the table above and presentation.
6. Render using Quarto: `quarto render presentation.qmd`.
7. Commit the rendered `presentation.html`, notebook, sources, figures, dependency pins, data documentation and decision log. Do not commit data, secrets, environments or fitted weights. Review `git status` before staging.



The replacement notebook includes retained historical outputs and new reporting cells without outputs. A clean local rerun is still required; neither execution nor HTML rendering is certified merely by the existence of these files.

## Files

* `analysis.ipynb`: equations, diagnostics, simulation, intervals, backtests and limits.
* `PROPOSAL.md`: initial scope; retained from the author's existing repository.
* `decisions.md`: append-only analytical history and disclosures.
* `presentation.qmd`: title plus Action, Reason, Risk and Value slides.
* `CHECKLIST.md`: evidence mapping and explicit pending verification.
* `data/README.md`, `data/sha256.json`: provenance and exact snapshot fingerprints.
* `download\_data.py`: explicit separate retrieval, refusing overwrites.
* `fig/`: plots and derived result summaries, not raw input files.

## Limits

One asset and one final test period; overlapping targets; no formal significance claim; imperfect prediction intervals; close-to-close versus next-open mismatch; adjusted-opening-price approximation; assumed trading costs; no cash interest or taxes; opening-price drawdowns omit intraday losses. The risk target is not guaranteed.

## 

