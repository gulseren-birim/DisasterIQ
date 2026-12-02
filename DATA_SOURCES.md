# Data Sources and Provenance

## 1. USGS Earthquake ShakeMap

- Provider: United States Geological Survey (USGS)
- Event: 2019 Ridgecrest Earthquake, California
- Event ID: ci38457511
- Magnitude: 7.1
- Event date: July 5, 2019 (local time)
- Earthquake depth: 8 km
- Dataset: ShakeMap Atlas v4
- Processing date: June 3, 2020
- Input file: shake_result.hdf
- Grid dimensions: 581 × 474
- Total grid points: 275,394
- Maximum MMI: 8.73
- Seismic stations: 943
- Intensity observations: 4,177
- ShakeMap uncertainty grade: A

Source:
https://earthquake.usgs.gov/earthquakes/eventpage/ci38457511

Atlas reference:
https://www.usgs.gov/data/shakemap-atlas-v4-and-atlascat

Event identity and processing metadata were verified directly from the supplied HDF file.

## 2. CDC/ATSDR Social Vulnerability Index

- Provider: Centers for Disease Control and Prevention / Agency for Toxic Substances and Disease Registry
- Dataset vintage: Consistent with SVI 2018
- Geographic scope: California census tracts
- Input file: CALIFORNIA.csv
- Records: 8,041
- Variables: 124
- Unique census tract identifiers: 8,041

The dataset schema was compared against the published 2018 SVI documentation. The exact original download reference and file-level equivalence remain unverified.

Data source:
https://atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html

Technical documentation:
https://stacks.cdc.gov/view/cdc/127874

## 3. U.S. Census Bureau TIGER/Line

- Provider: United States Census Bureau
- Dataset vintage: 2018
- Geographic scope: California
- Geographic unit: Census tract
- Input file: tl_2018_06_tract.zip
- Records: 8,057

The dataset vintage, geographic scope, and usage conditions were verified directly from the accompanying metadata.

Original source:
https://www2.census.gov/geo/tiger/TIGER2018/TRACT/tl_2018_06_tract.zip

## 4. Derived Research Outputs

- disasteriq_risk_segments.csv
- disasteriq_aid_allocation.csv
- disasteriq_allocation_benchmark.csv
- risk_sensitivity.csv

These files represent processed regional analytical data and scenario-based computational outputs.

## 5. Data Licensing and Attribution

The MIT License applies to project software and documentation to the extent that the project author holds the relevant rights.

USGS-produced information is generally in the public domain, subject to applicable third-party exceptions.

Policy:
https://www.usgs.gov/faqs/are-usgs-reportspublications-copyrighted

TIGER/Line data may be reused with acknowledgment of the U.S. Census Bureau, as stated in the accompanying dataset metadata.

CDC/ATSDR SVI data are publicly available. Any applicable third-party data restrictions must be respected.

The software license does not override third-party data rights. Raw source datasets are not included in this repository.

## 6. Research Limitations

DisasterIQ is a retrospective research prototype. Modeled aid requirements and optimization results do not represent observed humanitarian demand or verified operational improvements.

The prototype is not intended for real-world emergency response decisions.
