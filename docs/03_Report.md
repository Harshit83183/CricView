# FINAL PROJECT REPORT

## CricView - Advanced IPL Performance Analytics Dashboard

Project Number: 21
Submitted By: Harshit Tiwari
Programme: B.Tech Second Year
Domain: Data Analytics and Business Intelligence

## 1. Abstract

CricView is an advanced data analytics project designed to
analyse historical Indian Premier League performance from
2008 to 2025.

The system integrates Python-based data processing, Oracle
relational database management and Power BI visualisation.

The project processes 278205 raw delivery records and
produces 278031 cleaned records covering 1169 matches
across 18 IPL seasons.

The system provides batting statistics, bowling statistics,
player rankings, franchise analysis, historical trends
and interactive player comparison.

## 2. Introduction

Cricket generates large volumes of statistical data.
Manual analysis of this information is time-consuming
and may introduce calculation errors.

CricView converts historical IPL records into structured
and meaningful insights through an integrated data
analytics pipeline.

## 3. Problem Statement

Existing raw cricket datasets require cleaning,
transformation and statistical processing before
meaningful performance comparisons can be performed.

The project addresses these challenges by providing
a structured database and interactive analytics dashboard.

## 4. Project Objectives

- Analyse 18 IPL seasons from 2008 to 2025.
- Clean and validate historical IPL records.
- Calculate accurate batting and bowling statistics.
- Implement relational database integrity.
- Generate season-wise player rankings.
- Develop an interactive eight-page dashboard.
- Validate statistical consistency across technologies.

## 5. Project Scope

The project focuses exclusively on historical IPL data.

It includes batting, bowling, franchise performance,
player comparison, historical records and scoring trends.

Live scores, international cricket, other leagues,
match predictions and additional innings are excluded.

## 6. Dataset Description

The project uses historical IPL match-level and
ball-by-ball CSV datasets.

Input files:

- matches_updated_ipl_upto_2025.csv
- deliveries_updated_ipl_upto_2025.csv

| Parameter | Value |
|---|---:|
| Seasons | 18 |
| Matches | 1169 |
| Raw deliveries | 278205 |
| Raw match columns | 28 |
| Raw delivery columns | 20 |
| Cleaned delivery columns | 18 |

Dataset attribution and listed licence are documented in Dataset_Source.md.

## 7. Data Cleaning and Preprocessing

Python and Pandas are used to clean and transform
the source datasets.

| Issue | Rule Applied | Rows Affected |
|---|---|---:|
| Exact duplicate records | Remove identical records | 3 |
| Additional innings | Retain innings 1 and 2 | 171 |
| Unmatched match IDs | Validate match references | 0 |
| Missing required fields | Validate mandatory values | 0 |

Data reconciliation:

278205 - 3 - 171 = 278031

Raw source files are preserved.

Nullable dismissed-player values are retained because
most deliveries do not result in a dismissal.

Repeated delivery coordinates are not automatically
removed because they may represent valid events.

## 8. System Architecture

    Raw IPL Dataset
           |
    Python Data Cleaning
           |
    Cleaned Dataset
           |
           +---- Python Analysis
           |          |
           |     Charts and Notebook
           |
    Oracle Database
           |
    Analytical SQL Views
           |
    Power BI Dashboard

## 9. Database Design

The database follows a delivery-level fact and
dimension architecture.

### 9.1 Fact Table

DELIVERIES stores cleaned delivery-level records
and calculated statistical indicators.

### 9.2 Dimension Tables

- DIM_SEASON
- DIM_MATCH
- DIM_PLAYER
- DIM_TEAM

### 9.3 Analytical Views

- BATTING_STATS
- BOWLING_STATS

The database design includes a surrogate delivery
identifier, primary keys and seven foreign key
relationships.

The ER diagram and SQL schema are maintained in
the project repository.

## 10. Implementation

### 10.1 Python Data Processing

The build.py module performs data cleaning,
transformation, statistical processing and
quality report generation.

### 10.2 Oracle Database Loading

The oracle/load.py module prepares dimension
records and loads cleaned delivery data.

Explicit column mappings allow Oracle to generate
delivery identifiers automatically.

The updated loader includes batch processing,
transaction rollback and reconciliation checks.

Fresh installation and runtime testing of the
updated loader remain pending.

### 10.3 SQL Analytics

Seven analytical SQL queries support:

- Season-wise batting rankings
- Season-wise bowling rankings
- Overall batting performance
- Overall bowling performance
- Franchise performance
- Season growth analysis
- Match phase analysis

The implementation uses JOIN, GROUP BY, CASE,
RANK and LAG operations.

### 10.4 Python Analysis

The analysis.py module generates KPI summaries,
analytical CSV reports and four visualisations.

The Jupyter Notebook documents the analytical
workflow, findings and recommendations.

### 10.5 Power BI Implementation

The dashboard contains eight analytical pages.

| Page | Purpose |
|---|---|
| Overview | Overall IPL KPIs |
| Batting | Batting performance and rankings |
| Bowling | Bowling performance and rankings |
| Player Profile | Individual player statistics |
| Compare | Independent player comparison |
| Teams | Franchise performance |
| Records | Historical cricket records |
| Insights | Statistical trends |

## 11. Statistical Methodology

| Metric | Formula |
|---|---|
| Batting Average | Runs / Dismissals |
| Strike Rate | 100 x Runs / Balls Faced |
| Bowling Average | Runs Conceded / Wickets |
| Bowling Economy | 6 x Runs Conceded / Legal Balls |
| Run Rate | 6 x Total Runs / Legal Balls |

Not-out innings do not increase dismissal counts.

Equal performance values receive equal competition
ranks.

Wides are excluded from balls faced.

Wides and no-balls are excluded from legal balls.

Run-outs are excluded from bowler-credited wickets.

Undefined ratios are not replaced with misleading
zero values.

## 12. Results and Performance Analysis

| Key Performance Indicator | Result |
|---|---:|
| IPL Seasons | 18 |
| Matches | 1169 |
| Cleaned Deliveries | 278031 |
| Batting Runs | 355082 |
| Total Runs | 373971 |
| Bowler Wickets | 12625 |
| Balls Faced | 268956 |
| Legal Balls | 267798 |
| Batting Average | 25.77 |
| Strike Rate | 132.02 |
| Bowling Economy | 8.23 |

All eleven reported Python and Oracle KPIs matched
during reconciliation testing.

## 13. Data Visualisation

### 13.1 Season Trends

![Season Trends](../reports/charts/01_season_trend.png)

### 13.2 Top Batsmen

![Top Batsmen](../reports/charts/02_top_batsmen.png)

### 13.3 Top Bowlers

![Top Bowlers](../reports/charts/03_top_bowlers.png)

### 13.4 Match Phase Analysis

![Match Phase Analysis](../reports/charts/04_phase_analysis.png)

## 14. Key Analytical Findings

### 14.1 Match Phase Performance

| Phase | Total Runs | Legal Balls | Run Rate |
|---|---:|---:|---:|
| Powerplay | 111300 | 83873 | 7.96 |
| Middle | 162249 | 123771 | 7.87 |
| Death | 100422 | 60154 | 10.02 |

The death-over scoring rate is approximately 27.35
percent higher than the middle-over scoring rate.

### 14.2 Historical Season Trends

The 2025 season recorded 25286 total runs,
the highest season total in the analysed dataset.

The 2009 season recorded 15344 total runs,
the lowest season total in the analysed dataset.

The 2025 total was approximately 50.43 percent
higher than the 2008 season total.

These comparisons represent aggregate season totals
and are influenced by the number of matches played.

### 14.3 Recommendations

- Evaluate specialist death-over batsmen and bowlers.
- Use season filters for fair historical comparisons.
- Compare players using multiple performance metrics.
- Consider minimum innings and delivery thresholds.
- Use per-match measures alongside season totals.
- Review franchise performance across multiple seasons.

These recommendations are descriptive and do not
constitute validated match outcome predictions.

## 15. Testing and Validation

| Test Category | Total | Passed |
|---|---:|---:|
| Python Automated Tests | 20 | 20 |
| Oracle Validation Tests | 22 | 22 |
| Combined | 42 | 42 |

Python results were confirmed through terminal output.
Final Oracle results were confirmed by the developer
during local execution.

Testing covers:

- Duplicate records
- Required fields
- Numerical ranges
- Match references
- KPI reconciliation
- Unique delivery identifiers
- Dimension references
- Primary and foreign key validation
- Not-out calculations
- Tied rankings
- Missing ball handling

## 16. Five-Player Statistical Validation

The following results were obtained from the
project's 2008 season batting analysis.

| Player | Runs | Average | Strike Rate |
|---|---:|---:|---:|
| Shaun Marsh | 616 | 68.44 | 139.68 |
| Gautam Gambhir | 534 | 41.08 | 140.90 |
| Sanath Jayasuriya | 514 | 42.83 | 166.34 |
| Shane Watson | 472 | 47.20 | 151.77 |
| Graeme Smith | 441 | 49.00 | 121.82 |

External reference values are recorded in the
project documentation.

Independent verification of all fifteen values
against official IPL records remains pending.

## 17. Project Deliverables

- Problem statement
- Project synopsis
- Software Requirements Specification
- Data dictionary
- Python cleaning and analysis scripts
- Oracle schema, loader, queries and views
- ER diagram
- Jupyter Notebook
- Power BI dashboard
- Data quality reports
- Automated testing reports
- GitHub README
- Final project report

## 18. Limitations

- Historical IPL data only.
- Additional innings are excluded.
- Source data may contain historical inconsistencies.
- Player names are used as identifiers.
- Exact duplicate removal depends on source assumptions.
- Historical franchise names require standardisation.
- Player photograph coverage may be incomplete.
- Dashboard response time has not been benchmarked.
- Fresh database installation requires final testing.
- Exact downloaded dataset version requires verification.

## 19. Future Scope

- Automated dataset updates.
- Stable player identifiers.
- Expanded player photograph coverage.
- Venue-specific analytics.
- Player consistency analysis.
- Automated dashboard deployment.
- Advanced statistical modelling.

## 20. AI Usage Disclosure

ChatGPT assisted with project planning, code generation,
debugging, statistical methodology, database design,
testing and documentation.

The developer performed local execution, database
configuration, dashboard integration and validation.

AI-generated material requires human review.

## 21. Conclusion

CricView demonstrates an integrated approach to
data engineering, relational databases, statistical
analysis and interactive business intelligence.

The project processes 278031 cleaned IPL delivery
records across 18 seasons and 1169 matches.

Python and Oracle KPI reconciliation demonstrates
consistency between the analytical implementations.

The dashboard supports historical IPL exploration,
player comparison and performance analysis.

Final academic acceptance remains subject to the
completion of outstanding verification requirements.

## 22. References

1. Official IPL statistics
   https://www.iplt20.com/stats/2008

2. Cricbuzz cricket statistics
   https://www.cricbuzz.com/

3. Oracle Database documentation
   https://docs.oracle.com/

4. Microsoft Power BI documentation
   https://learn.microsoft.com/power-bi/

5. Pandas documentation
   https://pandas.pydata.org/docs/

6. Matplotlib documentation
   https://matplotlib.org/stable/

7. Project repository
   https://github.com/Harshit83183/CricView

Dataset attribution is provided in Dataset_Source.md.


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
