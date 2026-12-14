# CricView – Advanced IPL Performance Analytics Dashboard

## Problem Statement

IPL generates large volumes of ball-by-ball cricket data, making
manual performance analysis and player comparison difficult.
Inconsistent records and complex statistical calculations can
reduce the reliability of performance insights.
CricView provides an integrated analytics solution using Python,
Oracle SQL and Power BI to support accurate and interactive
IPL performance analysis.

## Measurable Objectives

1. Clean and analyse IPL data covering 18 seasons from 2008 to 2025.
2. Achieve complete reconciliation of 11 key performance indicators
   between Python and Oracle SQL.
3. Calculate and validate batting and bowling statistics, including
   runs, wickets, averages, strike rates, economy and rankings.
4. Develop an interactive eight-page Power BI dashboard supporting
   season filtering, player comparison and performance analysis.

## Business Questions

1. Who are the highest-performing batsmen and bowlers in each season?
2. How has IPL scoring performance changed across seasons?
3. How do individual players compare across batting and bowling metrics?
4. Which franchises demonstrate strong historical performance?
5. Which match phase produces the highest scoring rate?

## Project Scope

### In Scope

- IPL seasons from 2008 to 2025
- Historical ball-by-ball data
- Batting and bowling performance
- Player and franchise comparison
- Season-wise trends and rankings
- Data cleaning and validation
- Interactive Power BI analytics

### Out of Scope

- International cricket and other leagues
- Live score streaming
- Match outcome prediction
- Betting and fantasy recommendations
- Additional innings and Super Overs

## Key Results

| Metric | Value |
|---|---:|
| Raw deliveries | 278205 |
| Exact duplicates removed | 3 |
| Additional innings deliveries excluded | 171 |
| Cleaned deliveries | 278031 |
| Matches | 1169 |
| Seasons | 18 |
| Batting runs | 355082 |
| Total runs | 373971 |
| Bowler wickets | 12625 |
| Batting average | 25.77 |
| Strike rate | 132.02 |
| Bowling economy | 8.23 |

## Acceptance Criteria

- Required data fields contain no missing values.
- Python and Oracle KPI results match.
- Fact records have valid dimension references.
- Automated validation tests pass.
- Player rankings support tied performances.
- Batting averages correctly handle not-out innings.
- Five-player statistics are validated against external references.
- Dashboard supports season filtering and player comparison.

## Validation Status

Python tests: 20/20 passed.
Oracle tests: 22/22 passed, as confirmed during local execution.
Independent official IPL statistics verification remains pending.
