# DisasterIQ V1.0
Retrospective earthquake-response decision-support research prototype. Not for operational decisions.

## Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
## Reproduce benchmark
`python research/verify.py`

See [technical report](research/technical_report.md). The application uses derived tract data. For full ETL, place the original ShakeMap HDF, TIGER ZIP and California SVI CSV beside the scripts in `research/`, install `requirements-research.txt`, then run integrate, risk engine and allocation scripts in that order. Raw inputs are not bundled here.

## Release gate
This is a GitHub staging package, not yet published. Confirm SVI vintage, exact source URLs, redistribution rights for derived data and select a code license before making public. No immigration or employer records belong in this repository. Map tiles require internet. No observed aid demand or trained ML.
