
# Research Reproducibility Guide

## 1. Overview

DisasterIQ supports computational reproducibility through
documented research methods, processed datasets, benchmark
results, and an automated verification script.

This guide describes how researchers can reproduce the
reported weighted unmet demand benchmark values.

## 2. Research Environment

The research framework is implemented in Python.

Research dependencies are documented in:

- requirements.txt
- requirements-research.txt

The research environment includes NumPy, pandas,
GeoPandas, h5py, Folium, and additional dependencies
specified in the requirements files.

## 3. Installation

Clone the repository:

```bash
git clone https://github.com/gulseren-birim/DisasterIQ.git
cd DisasterIQ
```

Create an isolated Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the research dependencies:

```bash
python -m pip install -r requirements-research.txt
```

## 4. Required Research Data

The benchmark verification script requires:

- data/disasteriq_risk_segments.csv
- data/disasteriq_allocation_benchmark.csv

The processed risk dataset is expected to contain
8,057 records with unique GEOID identifiers.

Data provenance and source information are documented
in DATA_SOURCES.md.

## 5. Benchmark Verification

From the repository root, execute:

```bash
python research/verify.py
```

The verification script evaluates:

- Dataset record count
- GEOID uniqueness
- Four resource capacity scenarios
- Weighted unmet demand benchmark consistency

Resource capacity scenarios:

- 30%
- 50%
- 70%
- 90%

The benchmark compares three allocation strategies
across the four capacity scenarios, producing
12 weighted unmet demand values.

Numerical consistency is evaluated using NumPy's
allclose function.

## 6. Expected Output

If the verification checks pass, the script prints:

```
12 benchmark values reproduced
```

An assertion failure indicates that at least one
verification condition was not satisfied.

## 7. Research Components

- research/disasteriq_integrate.py
- research/disasteriq_risk_engine.py
- research/disasteriq_allocation.py
- research/technical_report.md
- research/verify.py
- engine.py

## 8. Reproducibility Scope and Limitations

The verification procedure establishes computational
consistency with the stored weighted unmet demand
benchmark values.

It does not independently establish:

- Full reconstruction from original raw datasets
- Empirical humanitarian demand forecasting accuracy
- Real-world operational effectiveness
- External validation across multiple disaster events
- Reproducibility of every reported research metric

Some software dependencies are not version-pinned.
Exact environment replication may therefore require
additional dependency version documentation.

DisasterIQ remains an independent research prototype
requiring further validation before operational use.

## 9. Citation

Researchers using DisasterIQ should refer to the
CITATION.cff file for academic citation metadata.

## 10. License

DisasterIQ source code is distributed under the MIT
License. Third-party datasets remain subject to their
respective source terms and conditions.
