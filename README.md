# Crickiii - Advanced IPL Performance Analytics Dashboard

![Python](https://img.shields.io/badge/Python-Analytics-blue)
![Oracle](https://img.shields.io/badge/Oracle-SQL-red)
![PowerBI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)
![IPL](https://img.shields.io/badge/IPL-2008--2025-orange)


## Crickiii · Live Dashboard

[![Crickiii homepage showing IPL matches by season and the top 10 batters of 2025](docs/screenshots/crickiii-home.svg)](https://crickiii.vercel.app/)

[Open the interactive dashboard](https://crickiii.vercel.app/)

## Project Overview

CricView is an advanced IPL analytics platform integrating Python,
Oracle SQL and Power BI for historical cricket performance analysis.

- Project Number: 21
- Developer: Harshit Tiwari
- Programme: B.Tech Second Year
- Coverage: IPL 2008-2025

## Problem Statement

Manual analysis of large IPL datasets is time-consuming and prone
to statistical inconsistencies. CricView provides an integrated
solution for reliable statistical analysis and player comparison.

## Key Results

| Metric | Value |
|---|---:|
| Seasons | 18 |
| Matches | 1169 |
| Raw Deliveries | 278205 |
| Cleaned Deliveries | 278031 |
| Batting Runs | 355082 |
| Total Runs | 373971 |
| Bowler Wickets | 12625 |
| Batting Average | 25.77 |
| Strike Rate | 132.02 |
| Bowling Economy | 8.23 |

## Dashboard Features

| Page | Functionality |
|---|---|
| Overview | Overall KPIs |
| Batting | Batting statistics and rankings |
| Bowling | Bowling statistics and rankings |
| Player Profile | Individual player analysis |
| Compare | Two-player comparison |
| Teams | Franchise performance |
| Records | Historical records |
| Insights | Season trends |

## System Architecture

    Raw IPL CSV Files
           |
    Python Data Cleaning
           |
    Cleaned Dataset
           |
           +---- Python Analysis and Charts
           |
    Oracle Relational Database
           |
    SQL Analytical Views
           |
    Power BI Dashboard

## Technology Stack

- Python and Pandas
- Oracle Database and SQL
- Power BI Desktop
- Matplotlib
- Jupyter Notebook
- Microsoft Excel
- HTML, CSS and JavaScript
- Git and GitHub

## Database Design

Fact table: DELIVERIES

Dimension tables:

- DIM_SEASON
- DIM_MATCH
- DIM_PLAYER
- DIM_TEAM

Analytical views:

- BATTING_STATS
- BOWLING_STATS

The database uses a surrogate delivery identifier
and seven foreign key relationships.

## Data Cleaning

| Operation | Rows |
|---|---:|
| Raw deliveries | 278205 |
| Exact duplicates removed | 3 |
| Additional innings excluded | 171 |
| Unmatched match references | 0 |
| Missing required source fields | 0 |
| Final cleaned deliveries | 278031 |

Reconciliation: 278205 - 3 - 171 = 278031

## KPI Methodology

- Batting average = Runs / Dismissals
- Strike rate = 100 * Runs / Balls faced
- Bowling average = Runs conceded / Wickets
- Economy = 6 * Runs conceded / Legal balls
- Run rate = 6 * Total runs / Legal balls

The methodology handles not-out innings, tied rankings,
wides, no-balls, run-outs and undefined rate calculations.

## Analytical Insights

- Death-over scoring rate: 10.02
- Middle-over scoring rate: 7.87
- Death-over scoring is 27.35% higher than middle overs.
- Total runs in 2025: 25286
- Total runs in 2009: 15344

Season totals depend on the number of matches played.

## Python Visualisations

### Season Trends

![Season Trends](reports/charts/01_season_trend.png)

### Top Batsmen

![Top Batsmen](reports/charts/02_top_batsmen.png)

### Top Bowlers

![Top Bowlers](reports/charts/03_top_bowlers.png)

### Phase Analysis

![Phase Analysis](reports/charts/04_phase_analysis.png)

## Repository Structure

    CricView/
    |-- build.py
    |-- analysis.py
    |-- run_tests.py
    |-- validate_oracle.py
    |-- test_build.py
    |-- requirements.txt
    |-- Crickiii.pbix
    |-- Crickiii.pbip
    |-- Crickiii.Report/
    |-- Crickiii.SemanticModel/
    |-- data/
    |-- docs/
    |-- notebooks/
    |-- oracle/
    |-- reports/
    |-- tests/
    |-- web/
    |-- README.md

## Installation and Execution

### Step 1 - Clone Repository

    git clone https://github.com/Harshit83183/CricView.git
    cd CricView

### Step 2 - Install Dependencies

    python -m pip install -r requirements.txt

### Step 3 - Prepare Dataset

Place these original CSV files inside data/:

- matches_updated_ipl_upto_2025.csv
- deliveries_updated_ipl_upto_2025.csv

Execute:

    python build.py
    python analysis.py

### Step 4 - Configure Oracle

Install Oracle Database and SQL Developer.

Configure a CRICKIII user with required privileges
and tablespace quota.

Default database service:

    localhost:1521/FREEPDB1

Execute oracle/schema_verified.sql in a fresh empty
CRICKIII schema using SQL Developer.

Load cleaned data:

    python oracle/load.py

Credentials are entered interactively.

Fresh schema installation and loader runtime
verification remain pending.

### Step 5 - Test and Open Dashboard

    python run_tests.py
    python validate_oracle.py

Open Crickiii.pbix in Power BI Desktop.
Configure Oracle credentials and refresh the dashboard.

## Automated Testing

| Validation | Result |
|---|---|
| Python Tests | 20/20 PASS |
| Oracle Tests | 22/22 locally confirmed |
| Combined Tests | 42/42 |
| Python-Oracle KPI Matching | 11/11 |
| Missing Dimension References | 0 |

Testing evidence:

- reports/test_results.csv
- reports/oracle_validation.csv
- docs/quality.json
- docs/reconciliation.json
- docs/cleaning_log.csv

## Documentation

- [Problem Statement](docs/Problem_Statement.md)
- [Synopsis](docs/01_Synopsis.md)
- [SRS](docs/02_SRS.md)
- [Data Dictionary](docs/Data_Dictionary.xlsx)
- [ER Diagram](docs/ER_Diagram.md)
- [Analysis Notebook](notebooks/Analysis.ipynb)

## Data Sources and References

- Historical IPL match and delivery CSV dataset.
- Official IPL: https://www.iplt20.com/stats/2008
- Cricbuzz: https://www.cricbuzz.com/
- Oracle: https://docs.oracle.com/
- Power BI: https://learn.microsoft.com/power-bi/
- Pandas: https://pandas.pydata.org/docs/

Dataset attribution is documented in docs/Dataset_Source.md.
Independent official IPL statistics verification is pending.

## Assumptions and Limitations

- Historical IPL analysis only.
- Additional innings and Super Overs are excluded.
- Exact duplicates are treated as redundant.
- Player names are used as identifiers.
- Franchise names require standardisation.
- Missing ball information may affect rate calculations.
- Player photograph coverage may be incomplete.
- No live scores or match predictions.
- Dashboard response time has not been benchmarked.

## AI Usage Disclosure

ChatGPT assisted with planning, code generation, debugging,
database design, testing and documentation.

The developer performed local execution, database setup,
dashboard configuration and project integration.

AI-generated suggestions require human review and validation.

## Author

Harshit Tiwari

GitHub: https://github.com/Harshit83183

## Project Status

Core implementation is available. Final acceptance audit,
official statistics verification and
submission packaging remain pending.


## Dataset Attribution

- Dataset: IPL Ball By Ball 2008 to 2025
- Platform: Kaggle
- Publisher: David Gladson (dgsports)
- Version: 5
- Updated: 29 September 2025
- Listed licence: CC0 - Public Domain
- Original source: Cricsheet.org
- URL: https://www.kaggle.com/datasets/dgsports/ipl-ball-by-ball-2008-to-2022
- Licence metadata: https://nichedb.dev/i/752408277
- Coverage: IPL 2008-2025
- Raw matches: 1169
- Raw deliveries: 278205
- Cleaned deliveries: 278031

### Input Files

- matches_updated_ipl_upto_2025.csv
- deliveries_updated_ipl_upto_2025.csv

The Kaggle URL retains its original 2022 slug,
but the dataset listing covers seasons through 2025.

The listed licence was checked using indexed metadata.
Exact downloaded file version and checksums have not
been independently verified.


