# DisasterIQ

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25752357.svg)](https://doi.org/10.5281/zenodo.25752357)


### Disaster Response Intelligence & Resource Allocation Optimization

**Research Prototype | Version 1.0 | December 2026**

## Overview

DisasterIQ is a research-driven decision-support framework designed to explore how statistical modeling, geospatial analytics, social vulnerability assessment, and mathematical optimization can support disaster response and emergency resource allocation.

The project investigates how data-driven methodologies can improve the prioritization of affected communities and the allocation of limited humanitarian resources following natural disasters.

## Research Objectives

- Develop data-driven regional risk assessment methodologies.
- Integrate seismic hazard and social vulnerability indicators.
- Estimate humanitarian resource requirements under alternative disaster scenarios.
- Optimize emergency resource allocation under capacity constraints.
- Evaluate trade-offs between allocation efficiency and equitable resource distribution.
- Establish a foundation for future AI-enabled disaster response research.

## Case Study: 2019 Ridgecrest Earthquake, California

The initial research prototype uses historical earthquake data and regional socioeconomic indicators to demonstrate the proposed methodological framework.

| Research Indicator | Result |
|---|---:|
| Census tracts analyzed | 8,057 |
| Census tracts classified | 6,915 |
| Unclassified census tracts | 1,142 |
| Allocation strategies | 3 |
| Comparative scenario experiments | 12 |

## Research Architecture

The framework consists of four interconnected analytical components:

1. **Regional Risk Intelligence:** Geospatial hazard assessment and social vulnerability analysis.
2. **Aid Demand Estimation:** Scenario-based humanitarian resource requirement modeling.
3. **Resource Allocation Optimization:** Mathematical optimization under resource constraints.
4. **Scenario Simulation and Benchmarking:** Comparative evaluation of alternative allocation strategies.

## Preliminary Findings

Under the baseline scenario with resources covering 50% of modeled demand:

| Allocation Strategy | Reduction in Weighted Unmet Demand |
|---|---:|
| Proportional Allocation | Baseline |
| Priority-Based Optimization | 9.10% |
| Fairness-Constrained Optimization | 7.61% |

These preliminary results demonstrate the potential of mathematical optimization to improve modeled resource allocation outcomes while incorporating minimum regional coverage constraints.

The reported improvements are scenario-based computational results, not observed improvements in real-world disaster response operations.

## Data Sources

- United States Geological Survey (USGS) — ShakeMap earthquake data.
- CDC/ATSDR — Social Vulnerability Index (SVI).
- United States Census Bureau — TIGER/Line geographic data.

The application uses derived census tract-level analytical data. Original raw datasets are not bundled in this repository.

Exact source versions, download references, and redistribution conditions remain subject to final verification before public release.

## Technology Stack

- Python
- Pandas and NumPy
- SciPy and HiGHS Optimization
- Geospatial Data Processing
- Plotly
- Streamlit

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Reproduce Benchmark Results

```bash
python research/verify.py
```

## Future Research Directions

- Empirical calibration of humanitarian demand estimation.
- Machine learning-based predictive intelligence.
- Multi-disaster and multi-region validation.
- Emergency logistics and transportation network optimization.
- Dynamic resource allocation under uncertainty.
- Integration of real-time disaster information.
- Collaboration with disaster management researchers and relevant institutions.

## Research Status and Limitations

DisasterIQ is an early-stage retrospective research prototype.

Risk thresholds, demand parameters, and allocation constraints are experimental assumptions. The current implementation does not include a trained machine learning model, observed humanitarian demand validation, or operational deployment.

The framework is intended for research and methodological exploration, not real-world emergency response decisions.

## Research Reproducibility

DisasterIQ provides an automated benchmark verification
script and a documented computational research workflow.

- [Reproducibility Guide](REPRODUCIBILITY.md)
- [Technical Research Report](research/technical_report.md)
- [Data Sources and Provenance](DATA_SOURCES.md)
- [Version History](CHANGELOG.md)
- [Citation Metadata](CITATION.cff)

The verification procedure checks 12 weighted unmet demand
benchmark values across four resource capacity scenarios.

These results represent computational research findings,
not independently validated operational outcomes.


## Author

**Gülseren Birim İlgün**

M.Sc. in Statistics

Research Interests: Statistical Modeling, Decision Science, Predictive Analytics, Artificial Intelligence, Resource Allocation Optimization, and Disaster Resilience.

## Publication Status

Research prototype under development. Public release is subject to final data provenance, redistribution, and software licensing review.
