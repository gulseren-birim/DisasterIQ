# Data Sources and Provenance

## 1. USGS Earthquake ShakeMap

- Provider: United States Geological Survey (USGS)
- Event: 2019 Ridgecrest Earthquake, California
- Event ID: ci38457511
- Input file: shake_result.hdf
- Variables: Modified Mercalli Intensity (MMI), Peak Ground Acceleration (PGA), Peak Ground Velocity (PGV)
- Event reference: https://earthquake.usgs.gov/earthquakes/eventpage/ci38457511
- Provider website: https://earthquake.usgs.gov/

## 2. CDC/ATSDR Social Vulnerability Index

- Provider: Centers for Disease Control and Prevention / Agency for Toxic Substances and Disease Registry
- Geographic scope: California census tracts
- Input file: CALIFORNIA.csv
- Variables: Population estimates, overall social vulnerability ranking, and four thematic vulnerability rankings
- Provider website: https://www.atsdr.cdc.gov/place-health/php/svi/

The exact dataset vintage and original download reference remain subject to verification.

## 3. U.S. Census Bureau TIGER/Line

- Provider: United States Census Bureau
- Geographic scope: California census tracts
- Dataset vintage: 2018
- Input file: tl_2018_06_tract.zip
- Variables: Geographic identifiers and census tract reference coordinates
- Provider website: https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html

## 4. Derived Research Outputs

The following files contain processed analytical data and scenario-based computational results:

- disasteriq_risk_segments.csv
- disasteriq_aid_allocation.csv
- disasteriq_allocation_benchmark.csv
- risk_sensitivity.csv

These outputs represent census tract-level analysis rather than individual-level records.

## 5. Data Licensing

The MIT License applies to original project software and associated documentation to the extent that the project author holds the relevant rights.

Third-party datasets remain subject to their respective providers' terms and conditions. The software license does not override those conditions.

Dataset provenance and redistribution permissions must be confirmed before public release.

## 6. Research Limitations

The derived datasets are intended for retrospective research and methodological exploration.

Scenario-based demand estimates and allocation results do not represent observed humanitarian demand or verified operational outcomes. The prototype is not intended for real-world emergency response decisions.
