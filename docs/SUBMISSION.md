# Crickiii — Project 21
## Problem and KPIs
Explore IPL player performance across 2008–2025. Runs = batter runs; batting average = runs / dismissals; strike rate = 100 × runs / balls faced; wickets = bowler-credited dismissals; bowling average = conceded runs / wickets; economy = 6 × conceded runs / legal balls. Undefined ratios remain blank. Rankings use competition rank in SQL. Super-over innings excluded. Three identical raw rows retained for review, not silently deleted.
## Model
DimSeason (1) → (*) DELIVERIES, BATTING_STATS, BOWLING_STATS. DimPlayer (1) → (*) BATTING_STATS, BOWLING_STATS. ComparePlayerA and ComparePlayerB are disconnected selectors. Delivery player roles are applied by measures. See semantic model for exact relationships.
## Findings
Local cleaned data contains 278034 deliveries across 1169 matches and 18 seasons. 171 raw records are excluded because innings exceed two. Five-player local calculations are in five_player_local_validation.csv; official IPL comparison remains outstanding. Do not label local results official.
## One-pass acceptance test
Open Crickiii.pbip, refresh existing Oracle connection, check 2008: 58 matches, 13489 deliveries, SE Marsh 616 runs, 68.44 average, 139.68 strike rate; Sohail Tanvir 22 wickets. Compare Kohli and Sharma for 2008: 165 and 404 runs. Change one selector and verify other stays unchanged; verify photos follow selections or are blank. Test navigation Ctrl+click, both scatter plots, Insights detail, all eight pages, and save as PBIX. Check official IPL stats for five players at https://www.iplt20.com/stats/2008. Record discrepancies, do not overwrite results to force a match. Run oracle/validation.sql in existing schema; do not rerun DDL on populated database.
## Remaining limitations
Native continuous animation, complete portrait coverage, conditional-format heatmap and drill-through are not implemented. Season/player detail is a table, not a heatmap. Power BI Desktop execution of this package, official verification, GitHub publication and demo recording require local action.
## Demo and GitHub
Show problem, data cleaning and reconciliation, Oracle ranking, overview filter, batting/bowling, comparison, insights and limitations in a 3–5 minute recording. Commit actual work in logical stages; do not fabricate history. Exclude credentials and Power BI local caches. Publish only data and photos you have rights to redistribute.
