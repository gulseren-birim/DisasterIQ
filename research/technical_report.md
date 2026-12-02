# DisasterIQ V1.0 — Preliminary technical research report

**Case:** 2019 Ridgecrest earthquake, California (USGS event ci38457511). **Status:** retrospective proof of concept, not an operational system. Prepared 2 December 2026.

## Objective and data
Investigate whether hazard and social vulnerability can inform scenario-based emergency resource allocation. Inputs: USGS ShakeMap HDF, Census TIGER/Line 2018 California tract boundaries and California SVI CSV. SVI vintage is not confirmed; verify provenance before public release. Tract reference points are sampled using regular-grid interpolation, not population-weighted exposure. Missing or invalid inputs remain Unknown. The 2022 county SVI file is archived but not used.

## Methods
Hazard H = clip((MMI−4)/4, 0, 1). Priority R = H × (0.5 + 0.5 × SVI). Experimental class thresholds: 0.25, 0.50, 0.75. Eligibility requires MMI, valid SVI and positive population. Scenario demand D = ceil(population × 0.20 × clip((MMI−5)/3, 0, 1)). Positive-demand tracts enter allocation. Priority weight w = 1 + 3R. Minimize sum(w × (D−allocation)) subject to total allocation ≤ available supply and 0 ≤ allocation ≤ D. Fairness variant adds allocation ≥ 0.20D. SciPy HiGHS solves continuous kit equivalents. Proportional baseline allocates according to demand share.

## Results
Across 8,057 tracts, 6,915 are eligible. Segment counts: Low: 6,906, Unknown: 1,142, High: 4, Moderate: 3, Critical: 2.

|   capacity_ratio | method       |   demand |   supply |   weighted_unmet |   min_coverage |   unserved_tracts |   improvement_pct |
|-----------------:|:-------------|---------:|---------:|-----------------:|---------------:|------------------:|------------------:|
|              0.3 | proportional |     5484 |     1645 |         10772.6  |            0.3 |                 0 |             0     |
|              0.3 | priority     |     5484 |     1645 |         10062.2  |            0   |                 7 |             6.594 |
|              0.3 | fairness     |     5484 |     1645 |         10417.4  |            0.2 |                 0 |             3.296 |
|              0.5 | proportional |     5484 |     2742 |          7694.28 |            0.5 |                 0 |             0     |
|              0.5 | priority     |     5484 |     2742 |          6994.18 |            0   |                 6 |             9.099 |
|              0.5 | fairness     |     5484 |     2742 |          7108.66 |            0.2 |                 0 |             7.611 |
|              0.7 | proportional |     5484 |     3838 |          4618.81 |            0.7 |                 0 |             0     |
|              0.7 | priority     |     5484 |     3838 |          4067.63 |            0   |                 4 |            11.933 |
|              0.7 | fairness     |     5484 |     3838 |          4124.48 |            0.2 |                 0 |            10.703 |
|              0.9 | proportional |     5484 |     4935 |          1540.54 |            0.9 |                 0 |             0     |
|              0.9 | priority     |     5484 |     4935 |          1231.8  |            0   |                 3 |            20.041 |
|              0.9 | fairness     |     5484 |     4935 |          1257.4  |            0.2 |                 0 |            18.379 |

## Reproducibility and limitations
All 12 weighted-unmet benchmark values were reproduced from the packaged data and engine during this packaging run. The local screenshot demonstrates the regional interface only; other browser tabs have not been independently tested here. The objective favors its own priority weights by construction; improvement is not external validation. No observed aid demand, calibrated damage prediction, trained ML, routing, depot capacity, integer kits, or field deployment. Sensitivity results are included. No claim of real-world effectiveness.

## Future research
Confirm source vintage and redistribution terms; validate against observed outcomes, compare alternative risk models and additional events, extend to transport constraints and seek stakeholder feedback. These are proposed activities, not completed work.
