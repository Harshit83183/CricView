# SOFTWARE REQUIREMENTS SPECIFICATION

## CricView - Advanced IPL Performance Analytics Dashboard

Project Number: 21
Author: Harshit Tiwari
Programme: B.Tech Second Year
Document Version: 1.0

## 1. Introduction

### 1.1 Purpose

This document defines the functional, non-functional, data
and technical requirements of CricView, an advanced IPL
performance analytics dashboard.

### 1.2 Scope

The system analyses historical IPL data from 2008 to 2025
using Python, Oracle SQL and Power BI.

### 1.3 Intended Audience

- Academic evaluators
- Cricket analysts
- Cricket enthusiasts
- Students and researchers
- Project developers

## 2. Overall Description

### 2.1 System Architecture

Raw IPL CSV Dataset
        |
Python Data Cleaning and Validation
        |
Cleaned Dataset
        |
Oracle Relational Database
        |
SQL Views and KPI Aggregation
        |
Power BI Interactive Dashboard

Python Analysis also generates charts, KPI reports,
data quality reports and Jupyter Notebook outputs.

### 2.2 User Characteristics

Users should possess basic computer knowledge.
SQL or programming knowledge is not required for
dashboard interaction.

### 2.3 Assumptions

- Historical source data is reasonably accurate.
- Oracle Database is available during data loading.
- Power BI Desktop is available for dashboard access.
- Player names are used as player identifiers.
- Standard IPL innings contain a maximum of 20 overs.
- Additional innings and Super Overs are excluded.
- Historical franchise names require standardisation.

### 2.4 Constraints

- Historical data is limited to 2008-2025.
- The system does not provide live cricket scores.
- Dashboard refresh requires access to the data source.
- Missing ball information may affect rate calculations.
- External statistics depend on source availability.

## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Import match-level and delivery-level CSV files | High |
| FR-02 | Identify and remove exact duplicate records | High |
| FR-03 | Validate required fields and numerical ranges | High |
| FR-04 | Generate data cleaning and reconciliation reports | High |
| FR-05 | Load cleaned data into Oracle Database | High |
| FR-06 | Maintain primary and foreign key integrity | High |
| FR-07 | Calculate batting runs and dismissals | High |
| FR-08 | Calculate batting average and strike rate | High |
| FR-09 | Calculate wickets and bowling economy | High |
| FR-10 | Generate season-wise player rankings | High |
| FR-11 | Handle tied rankings correctly | High |
| FR-12 | Handle not-out innings correctly | High |
| FR-13 | Support season-wise dashboard filtering | High |
| FR-14 | Display individual player profiles | High |
| FR-15 | Compare two independently selected players | High |
| FR-16 | Analyse franchise performance | High |
| FR-17 | Display historical records and trends | Medium |
| FR-18 | Analyse Powerplay, Middle and Death overs | Medium |
| FR-19 | Support dashboard navigation | High |
| FR-20 | Support player drill-through | High |
| FR-21 | Display player photographs where available | Medium |
| FR-22 | Generate Python charts and analysis reports | High |
| FR-23 | Execute automated validation tests | High |
| FR-24 | Validate five players against official IPL records | High |

## 4. Non-Functional Requirements

| ID | Category | Measurable Requirement | Priority |
|---|---|---|---|
| NFR-01 | Accuracy | All 11 Python and Oracle KPIs must match | High |
| NFR-02 | Data Integrity | Zero orphan foreign key references | High |
| NFR-03 | Reliability | All 42 automated tests must pass | High |
| NFR-04 | Performance | Target dashboard filter response within 5 seconds | Medium |
| NFR-05 | Usability | All eight dashboard pages accessible through navigation | High |
| NFR-06 | Security | Zero hardcoded database passwords in source code | High |
| NFR-07 | Maintainability | Separate cleaning, loading, analysis and testing modules | High |
| NFR-08 | Reproducibility | Successful setup from documented installation steps | High |
| NFR-09 | Compatibility | Windows, Oracle Database and Power BI Desktop | High |
| NFR-10 | Recoverability | Failed database loading must roll back uncommitted changes | High |
| NFR-11 | Traceability | All cleaning exclusions recorded with affected row counts | High |
| NFR-12 | Consistency | Consistent dashboard colours, labels and KPI definitions | Medium |

## 5. Data Requirements

### 5.1 Input Data

- matches_updated_ipl_upto_2025.csv
- deliveries_updated_ipl_upto_2025.csv

### 5.2 Processed Data

| Parameter | Value |
|---|---:|
| Raw deliveries | 278205 |
| Exact duplicates removed | 3 |
| Additional innings deliveries excluded | 171 |
| Cleaned deliveries | 278031 |
| Matches | 1169 |
| Seasons | 18 |

### 5.3 Database Requirements

Fact Table:
- DELIVERIES

Dimension Tables:
- DIM_SEASON
- DIM_MATCH
- DIM_PLAYER
- DIM_TEAM

Analytical Views:
- BATTING_STATS
- BOWLING_STATS

Database integrity requirements:
- Unique delivery identifier
- Seven foreign key relationships
- Required field validation
- Numerical range validation
- Nullable dismissed-player field

## 6. KPI Definitions

| KPI | Calculation |
|---|---|
| Batting Runs | Sum of batsman runs |
| Total Runs | Batting runs plus extras |
| Batting Average | Batting runs divided by dismissals |
| Strike Rate | 100 multiplied by runs divided by balls faced |
| Bowler Wickets | Sum of bowler-credited wickets |
| Bowling Average | Runs conceded divided by wickets |
| Bowling Economy | 6 multiplied by runs conceded divided by legal balls |
| Run Rate | 6 multiplied by total runs divided by legal balls |
| Player Rank | Competition ranking based on performance |

### 6.1 Statistical Rules

- Not-out innings do not increase dismissal counts.
- Wide deliveries are excluded from balls faced.
- Wides and no-balls are excluded from legal balls.
- Run-outs are excluded from bowler-credited wickets.
- Byes, leg-byes and penalty runs are excluded from
  bowler-conceded runs.
- Division by zero produces an undefined result, not zero.
- Missing ball information suppresses affected rate calculations.
- Equal performance values receive equal competition ranks.
- Powerplay: overs 0-5 in zero-based source indexing.
- Middle overs: overs 6-14.
- Death overs: overs 15-19.

## 7. Dashboard Requirements

| Page | Purpose |
|---|---|
| Overview | IPL summary and major KPIs |
| Batting | Batting statistics and rankings |
| Bowling | Bowling statistics and rankings |
| Player Profile | Individual player performance |
| Compare | Independent two-player comparison |
| Teams | Franchise performance analysis |
| Records | Historical cricket records |
| Insights | Trends and analytical findings |

## 8. Hardware and Software Requirements

Recommended Hardware:
- 64-bit computer
- 8 GB RAM minimum recommended
- 16 GB RAM preferred
- Sufficient storage for Oracle and Power BI

Software:
- Windows
- Python 3
- Pandas
- Matplotlib
- Openpyxl
- Python-oracledb
- Oracle Database
- Oracle SQL Developer
- Power BI Desktop
- Jupyter Notebook
- Git
- VS Code

## 9. Acceptance Criteria

| ID | Acceptance Criterion | Current Status |
|---|---|---|
| AC-01 | Raw-to-cleaned row counts reconcile | Passed |
| AC-02 | Zero missing required source fields | Passed |
| AC-03 | Zero exact duplicate cleaned records | Passed |
| AC-04 | All 11 Python-Oracle KPIs match | Passed |
| AC-05 | All 20 Python tests pass | Passed |
| AC-06 | All 22 Oracle tests pass | User confirmed |
| AC-07 | Seven enabled and validated foreign keys | User confirmed |
| AC-08 | Correct handling of not-out innings | Passed |
| AC-09 | Correct handling of tied rankings | Passed |
| AC-10 | Eight-page Power BI dashboard available | Implemented |
| AC-11 | Independent player comparison works | Previously tested |
| AC-12 | Official IPL statistics match for five players | Pending |
| AC-13 | Corrected dashboard refresh succeeds | User confirmed |
| AC-14 | Fresh database setup and loader execution succeed | Pending |
| AC-15 | Dashboard response time meets target | Not measured |
| AC-16 | Player drill-through works | Requires final verification |
| AC-17 | Player photographs update correctly | Requires final verification |
| AC-18 | Original dataset licence and URL documented | Pending |

## 10. Risks and Limitations

- Source data may contain historical inconsistencies.
- Exact duplicate removal assumes identical records are redundant.
- Player names may contain inconsistent spelling.
- Franchise names have changed across IPL seasons.
- Excluding additional innings limits statistical coverage.
- Historical season totals depend on the number of matches.
- Player photograph coverage may be incomplete.
- Local Oracle configuration affects reproducibility.

## 11. Future Enhancements

- Automated dataset updates.
- Stable player and franchise identifiers.
- Expanded player photograph coverage.
- Venue-specific performance analytics.
- Advanced player consistency analysis.
- Automated dashboard deployment.

## 12. Conclusion

CricView integrates data engineering, relational database
management, statistical analysis and interactive business
intelligence to analyse historical IPL performance.

Final acceptance requires successful validation of all
remaining mandatory requirements.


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
