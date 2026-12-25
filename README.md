# Fund fee drag model

**Investment research · Illustrative model**

## Research question
How do annual fees affect compounded wealth?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Compound a fictional 100,000 at 6% gross return, applying the annual fee after growth. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
Constant returns and annual fee timing. Excludes taxes and cash flows. This educational example is not investment advice.

## Research interpretation

**Working view.** Recurring fees reduce both current wealth and the capital available to compound later.

**Evidence and calculation.** With 100,000 starting wealth and 6% gross annual return, 20 years gives about 320,714 without fees and 214,111 with a 2% annual fee under the model timing.

**Counterargument.** Real returns vary and fee schedules can include performance fees, taxes and flows.

**Decision and monitoring.** Compare net returns using the actual fee schedule and a consistent risk benchmark.
