import nbformat as nbf
from pathlib import Path

Path("notebooks").mkdir(exist_ok=True)

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# CricView - Advanced IPL Analytics
### Project 21 | IPL 2008-2025
**Author:** Harshit Tiwari

## 1. Problem Statement
IPL generates large volumes of delivery-level data.
This project transforms historical IPL records into
meaningful batting, bowling and team performance insights
using Python, Oracle SQL and Power BI.

## 2. Objectives
- Analyze historical IPL performance.
- Calculate reliable batting and bowling KPIs.
- Identify leading players and scoring trends.
- Compare performance across match phases.
""")

md("""## 3. Import Libraries and Load Data
The cleaned dataset is loaded to ensure that all
analysis uses the validated delivery records.
""")

code("""import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path
from IPython.display import display, Image

ROOT = Path.cwd()
if not (ROOT / "data/cleaned.csv").exists():
    ROOT = ROOT.parent

df = pd.read_csv(ROOT / "data/cleaned.csv")
print("Dataset shape:", df.shape)
display(df.head())
""")

md("""## 4. Data Quality Validation
Validate required fields, numerical ranges and
reconciliation totals before interpreting results.
Player dismissed is intentionally nullable.
""")

code("""required = [
    "matchId", "year", "inning", "over", "ball",
    "batsman", "bowler", "batting_team",
    "bowling_team", "runs", "total", "faced",
    "legal", "outs", "wicket", "conceded", "missing"
]

assert df[required].isna().sum().sum() == 0
assert df["inning"].isin([1, 2]).all()
assert df["over"].between(0, 19).all()
assert (df["runs"] >= 0).all()
assert (df["total"] >= df["runs"]).all()
assert (df["legal"] <= df["faced"]).all()
assert (df["wicket"] <= df["outs"]).all()

quality = json.loads(
    (ROOT / "docs/reconciliation.json").read_text()
)

display(pd.Series(quality))
print("Notebook validation: PASS")
""")

md("""## 5. Key Performance Indicators

Batting average = batting runs / dismissals.

Strike rate = 100 x batting runs / balls faced.

Bowling economy = 6 x conceded runs / legal balls.

Undefined ratios are represented as null rather than zero.
""")

code("""kpis = json.loads(
    (ROOT / "reports/kpis.json").read_text()
)
display(pd.DataFrame(
    kpis.items(), columns=["Metric", "Value"]
))

assert kpis["deliveries"] == len(df)
assert kpis["batting_runs"] == int(df["runs"].sum())
assert kpis["bowler_wickets"] == int(df["wicket"].sum())
""")

md("""## 6. Season-wise Performance
Season totals reveal scoring volume. Runs per match
are also calculated to account for differences
in the number of recorded matches.
""")

code("""season = df.groupby("year").agg(
    runs=("runs", "sum"),
    matches=("matchId", "nunique")
)

season["runs_per_match"] = (
    season["runs"] / season["matches"]
)

season["growth_pct"] = (
    season["runs"].pct_change() * 100
)

display(season.round(2))
display(Image(filename=str(
    ROOT / "reports/charts/01_season_trend.png"
)))

print("Highest total season:", season.runs.idxmax())
print("Highest batting runs:", season.runs.max())
print("Lowest total season:", season.runs.idxmin())
print("Highest runs per match:",
      season.runs_per_match.idxmax())
""")

md("""## 7. Batting Performance
Players are ranked by cumulative batting runs.
Dismissals include non-striker dismissals where applicable.
Tied run totals receive equal ranks.
""")

code("""batting = df.groupby("batsman").agg(
    runs=("runs", "sum"),
    balls=("faced", "sum"),
    missing_data=("missing", "max")
)

dismissals = df.groupby("player_dismissed")["outs"].sum()

batting["dismissals"] = dismissals.reindex(
    batting.index
).fillna(0)

batting["average"] = (
    batting.runs / batting.dismissals.replace(0, float("nan"))
)

batting["strike_rate"] = (
    100 * batting.runs /
    batting.balls.replace(0, float("nan"))
).where(~batting.missing_data.astype(bool))

batting["rank"] = batting.runs.rank(
    ascending=False, method="min"
).astype(int)

display(batting.sort_values(
    "runs", ascending=False
).head(10).round(2))

display(Image(filename=str(
    ROOT / "reports/charts/02_top_batsmen.png"
)))
""")

md("""## 8. Bowling Performance
Bowling performance is evaluated using wickets,
bowling average and economy.
Only bowler-credited wickets are counted.
""")

code("""bowling = df.groupby("bowler").agg(
    wickets=("wicket", "sum"),
    conceded=("conceded", "sum"),
    legal_balls=("legal", "sum"),
    missing_data=("missing", "max")
)

bowling["average"] = (
    bowling.conceded /
    bowling.wickets.replace(0, float("nan"))
)

bowling["economy"] = (
    6 * bowling.conceded /
    bowling.legal_balls.replace(0, float("nan"))
).where(~bowling.missing_data.astype(bool))

bowling["rank"] = bowling.wickets.rank(
    ascending=False, method="min"
).astype(int)

display(bowling.sort_values(
    "wickets", ascending=False
).head(10).round(2))

display(Image(filename=str(
    ROOT / "reports/charts/03_top_bowlers.png"
)))
""")

md("""## 9. Match Phase Analysis
Standard T20 over ranges are used:
Powerplay: overs 1-6.
Middle: overs 7-15.
Death: overs 16-20.

These are analytical categories, not adjusted
powerplay rules for shortened matches.
""")

code("""phase = pd.read_csv(
    ROOT / "reports/phase_analysis.csv"
).set_index("phase")

display(phase.round(2))

display(Image(filename=str(
    ROOT / "reports/charts/04_phase_analysis.png"
)))

growth = 100 * (
    phase.loc["Death", "run_rate"] /
    phase.loc["Middle", "run_rate"] - 1
)

print(f"Death vs middle scoring increase: {growth:.2f}%")
""")

md("""## 10. Key Findings
The following insights are generated from the
actual analytical results rather than hardcoded
player statistics.
""")

code("""best_batter = batting.runs.idxmax()
best_bowler = bowling.wickets.idxmax()

print(f"Leading batter: {best_batter}")
print(f"Batting runs: {batting.runs.max():,}")
print(f"Leading bowler: {best_bowler}")
print(f"Wickets: {bowling.wickets.max():,}")
print(f"Highest scoring phase: {phase.run_rate.idxmax()}")
print(f"Highest phase run rate: {phase.run_rate.max():.2f}")
print(f"Highest season total: {season.runs.max():,}")
print(f"Overall batting average: {kpis['batting_average']}")
print(f"Overall strike rate: {kpis['strike_rate']}")
print(f"Overall bowling economy: {kpis['bowling_economy']}")
""")

md("""## 11. Recommendations
- Evaluate specialist death-over bowlers because
  death-over scoring exceeds 10 runs per over.
- Analyze middle-over batting strategies to improve
  scoring without ignoring wicket preservation.
- Compare players using multiple KPIs rather than
  cumulative runs or wickets alone.
- Apply minimum sample-size criteria when comparing
  player averages and strike rates.
- Use runs per match for cross-season comparisons.

## 12. Limitations
- Dataset covers IPL seasons 2008-2025 only.
- Three exact duplicate records were removed.
- Additional innings including super overs were excluded.
- Historical player and team names depend on source data.
- Standard over phases do not adjust for shortened matches.
- Historical associations do not establish causation.
- Independent official player-statistics verification
  is required before final acceptance.

## 13. Conclusion
CricView integrates Python data cleaning, Oracle
relational analytics and Power BI visualization.
The notebook provides reproducible descriptive
analysis and evidence-based recommendations.
""")

nb.cells = cells
nb.metadata["kernelspec"] = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3"
}

nbf.write(nb, "notebooks/Analysis.ipynb")

print("Notebook created successfully.")
print("Total cells:", len(cells))
