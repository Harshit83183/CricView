# CricView - Viva Preparation

Project Number: 21
Developer: Harshit Tiwari

## 1. Project Introduction

CricView is an advanced IPL performance analytics dashboard
that analyses historical IPL data from 2008 to 2025.

It integrates Python for data cleaning, Oracle SQL for
database management and Power BI for interactive visualisation.

The project analyses 1169 matches and 278031 cleaned
delivery records across 18 IPL seasons.

## 2. Project Workflow

1. Collect historical IPL CSV datasets.
2. Clean and validate data using Python and Pandas.
3. Generate calculated statistical indicators.
4. Load cleaned data into Oracle Database.
5. Calculate player statistics using SQL views.
6. Generate Python charts and analytical reports.
7. Visualise performance using Power BI.
8. Validate results through automated testing.

## 3. Source Code Explanation

### build.py

- Imports Pandas for data processing.
- Reads match and delivery CSV files.
- Validates match identifiers.
- Removes exact duplicate records.
- Excludes additional innings.
- Joins match information with delivery records.
- Calculates batting runs, legal balls and wickets.
- Generates cleaned.csv.
- Generates data quality and reconciliation reports.

### analysis.py

- Reads the cleaned dataset.
- Calculates overall performance indicators.
- Groups records by season and player.
- Calculates match-phase scoring rates.
- Generates four analytical charts.
- Saves KPI results in JSON and CSV formats.

### oracle/load.py

- Reads cleaned delivery records.
- Validates CSV column names.
- Converts numerical fields into suitable data types.
- Requests database credentials securely.
- Populates dimension tables.
- Inserts delivery records in batches.
- Performs reconciliation before committing.
- Rolls back changes if loading fails.

### oracle/queries.sql

- Calculates batting and bowling rankings.
- Performs season-wise performance analysis.
- Uses JOIN for relational data access.
- Uses GROUP BY for statistical aggregation.
- Uses CASE for conditional classification.
- Uses RANK for player rankings.
- Uses LAG for previous-season comparisons.

### run_tests.py

- Executes Python automated tests.
- Records individual test results.
- Generates reports/test_results.csv.

### validate_oracle.py

- Connects to Oracle Database.
- Compares Oracle KPIs with Python results.
- Checks delivery identifier uniqueness.
- Checks dimension references.
- Validates primary and foreign key constraints.
- Generates Oracle validation reports.

## 4. Important Viva Questions and Answers

### Q1. What is your project?

CricView is an advanced IPL analytics dashboard that
provides historical batting, bowling, player comparison
and franchise performance analysis.

### Q2. Why did you choose this project?

IPL generates large volumes of structured cricket data.
The project provides an opportunity to apply data cleaning,
SQL analytics, statistical calculations and business
intelligence to a real-world dataset.

### Q3. Why did you use Python?

Python provides efficient data processing libraries.
Pandas simplifies data cleaning, grouping, merging,
aggregation and statistical calculations.

### Q4. Why did you use Oracle SQL?

Oracle provides relational database management,
constraints, analytical functions, transaction
management and reliable statistical aggregation.

### Q5. Why did you use Power BI?

Power BI provides interactive charts, slicers,
player comparison and dashboard navigation without
requiring users to write SQL queries.

### Q6. How much data did you process?

Raw deliveries: 278205
Exact duplicates removed: 3
Additional innings excluded: 171
Cleaned deliveries: 278031
Matches: 1169
Seasons: 18

### Q7. How did you handle duplicate records?

Exact duplicate records were identified using Pandas
and removed. Repeated delivery coordinates were not
automatically removed because they may represent
different valid events.

### Q8. What is a star schema?

A star schema contains a central fact table connected
to dimension tables.

Our fact table is DELIVERIES.

Dimension tables are DIM_SEASON, DIM_MATCH,
DIM_PLAYER and DIM_TEAM.

### Q9. What is the difference between a primary key
and a foreign key?

A primary key uniquely identifies a record.
A foreign key references a primary or unique key
in another table and maintains referential integrity.

### Q10. Why did you create DELIVERY_ID?

Delivery coordinates may repeat in historical cricket
data. A surrogate DELIVERY_ID provides a unique
identifier for every fact record.

### Q11. How do you calculate batting average?

Batting Average = Total Runs / Total Dismissals

Not-out innings do not increase dismissal counts.

For example, 40 not out and 20 out produce
a batting average of 60.

### Q12. How do you calculate strike rate?

Strike Rate = 100 * Runs / Balls Faced

A batsman scoring 60 runs from 40 balls has
a strike rate of 150.

### Q13. How do you calculate bowling economy?

Economy = 6 * Runs Conceded / Legal Balls

For example, 24 runs conceded in 18 legal balls
produce an economy of 8.

### Q14. What is the difference between balls faced
and legal balls?

Wides are excluded from balls faced.
Wides and no-balls are excluded from legal balls.

These indicators serve different batting and
bowling statistical calculations.

### Q15. How do you handle tied rankings?

SQL RANK assigns equal ranks to equal values.

Example:

Runs: 100, 100, 80
Ranks: 1, 1, 3

### Q16. What is the difference between RANK,
DENSE_RANK and ROW_NUMBER?

RANK: 1, 1, 3
DENSE_RANK: 1, 1, 2
ROW_NUMBER: 1, 2, 3

Our performance rankings use competition ranking.

### Q17. What is the purpose of LAG?

LAG accesses a previous row within an ordered
analytical result.

It is used to compare current-season performance
with previous-season performance.

### Q18. What is the difference between WHERE and HAVING?

WHERE filters individual records before aggregation.

HAVING filters grouped results after aggregation.

### Q19. What is a SQL view?

A view is a stored query that presents data
from one or more database tables.

Our project uses BATTING_STATS and BOWLING_STATS.

### Q20. What is the purpose of transaction rollback?

Rollback reverses uncommitted database changes.

The updated loader uses rollback to prevent
partially loaded data when an error occurs.

### Q21. What is DAX?

DAX stands for Data Analysis Expressions.

It is used in Power BI to create calculated
measures, columns and tables.

### Q22. What is a slicer?

A slicer is an interactive Power BI filtering
component used to select values such as
a particular IPL season or player.

### Q23. How does your player comparison work?

Independent player selection tables allow two
players to be selected separately.

Their performance measures are evaluated using
the corresponding player selection.

### Q24. How did you validate your project?

The project uses 20 Python tests and 22 Oracle
validation tests.

The final 42 successful tests were reported
during local execution.

Eleven Python and Oracle KPIs were reconciled.

### Q25. What are your main analytical findings?

Powerplay run rate: 7.96
Middle-over run rate: 7.87
Death-over run rate: 10.02

Death-over scoring is approximately 27.35 percent
higher than middle-over scoring.

### Q26. Which season recorded the highest total runs?

2025 recorded 25286 total runs in the analysed dataset.

However, season totals depend on the number of
matches and should not be confused with per-match
scoring performance.

### Q27. What are the limitations of your project?

- Historical IPL data only.
- No live score integration.
- Additional innings are excluded.
- Player names are used as identifiers.
- Player photograph coverage may be incomplete.
- Source data may contain inconsistencies.

### Q28. Did you use artificial intelligence?

Yes. ChatGPT assisted with planning, code generation,
debugging, testing and documentation.

Local execution, database configuration, dashboard
integration and validation were performed by the developer.

### Q29. What is the future scope?

Automated dataset updates, venue analysis,
stable player identifiers, advanced statistical
modelling and expanded player profiles.

### Q30. What makes your project advanced?

The project integrates multiple analytics technologies,
relational database constraints, analytical SQL functions,
statistical methodology, interactive player comparison
and automated data reconciliation.

## 5. Important Project Numbers

| Metric | Value |
|---|---:|
| Seasons | 18 |
| Matches | 1169 |
| Raw Deliveries | 278205 |
| Cleaned Deliveries | 278031 |
| Batting Runs | 355082 |
| Total Runs | 373971 |
| Bowler Wickets | 12625 |
| Balls Faced | 268956 |
| Legal Balls | 267798 |
| Batting Average | 25.77 |
| Strike Rate | 132.02 |
| Bowling Economy | 8.23 |
| Dimension Tables | 4 |
| Fact Tables | 1 |
| SQL Views | 2 |
| Foreign Keys | 7 |
| Dashboard Pages | 8 |
| Python Charts | 4 |
| Reported Passed Tests | 42 |

## 6. One-Minute Project Introduction

Good morning sir and ma'am.

My project is CricView, an advanced IPL performance
analytics dashboard.

The objective is to transform historical cricket data
into reliable and meaningful statistical insights.

I have analysed 18 IPL seasons from 2008 to 2025,
covering 1169 matches and 278031 cleaned deliveries.

The project uses Python for data cleaning, Oracle SQL
for relational database management and statistical
aggregation, and Power BI for interactive visualisation.

The dashboard provides eight analytical pages,
including batting, bowling, player profiles,
player comparison and franchise performance.

The project also includes automated testing,
data quality reports and Python-Oracle KPI reconciliation.

Thank you.

## 7. Verification Notes

Official IPL five-player verification, fresh database
installation testing and certain dashboard functionality
checks require final acceptance verification.

Do not present pending requirements as completed
during the viva.
