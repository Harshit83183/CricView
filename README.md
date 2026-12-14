# CricView - IPL Analytics Dashboard

An advanced IPL analytics project built using Python, Oracle SQL and Microsoft Power BI.

## Dataset Coverage

| Metric | Value |
|---|---:|
| Seasons | 2008-2025 |
| Total Seasons | 18 |
| Matches | 1169 |
| Delivery Records | 278034 |
| Players | 768 |
| Franchises | 15 |
| Dashboard Pages | 8 |

## Technology Stack

- Python and Pandas
- Oracle Database
- SQL
- Microsoft Power BI
- DAX
- HTML and JavaScript
- Git and GitHub

## Dashboard Design Reference

![Dashboard Design](docs/approved-design.png)

## Dashboard Modules

- Overview
- Batting Analytics
- Bowling Analytics
- Player Profile
- Player Comparison
- Team Analytics
- Historical Records
- Season Insights

## System Architecture

Raw IPL Dataset > Python Processing > Data Validation > Oracle Database > SQL Views > Power BI > Interactive Dashboard

## Key Performance Indicators

| KPI | Formula |
|---|---|
| Batting Average | Runs / Dismissals |
| Strike Rate | Runs / Balls Faced * 100 |
| Bowling Average | Runs Conceded / Wickets |
| Economy Rate | Runs Conceded / Legal Balls * 6 |

## Project Files

- build.py - Data processing
- test_build.py - Python tests
- oracle/ - Database scripts
- docs/ - Project documentation
- web/ - Web dashboard component
- Crickiii.Report/ - Power BI report definitions
- Crickiii.SemanticModel/ - Power BI data model
- Crickiii.pbix - Native Power BI dashboard
- Crickiii.pbip - Editable Power BI project

## Getting Started

1. Clone the repository.
2. Install dependencies using pip install -r requirements.txt.
3. Configure Oracle Database.
4. Prepare the IPL dataset locally.
5. Open Crickiii.pbix in Power BI Desktop.
6. Configure the Oracle connection before refreshing.

## Validation

- Data quality checks
- Dataset reconciliation
- Python unit tests
- Oracle SQL validation
- Ranking tie handling
- Not-out handling
- Five-player local statistical validation

## Current Status

The core analytics dashboard is operational.
Official IPL statistics verification, dataset reproduction instructions and final documentation are pending.

## Author

Harshit Tiwari

B.Tech Student

GitHub: https://github.com/Harshit83183
