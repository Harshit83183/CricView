import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
CHARTS = REPORTS / "charts"

CHARTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(ROOT / "data/cleaned.csv")

navy = "#20395F"
orange = "#F28C28"
purple = "#7950B8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.titleweight": "bold",
    "axes.labelcolor": navy,
    "axes.titlecolor": navy
})

runs = int(df["runs"].sum())
wickets = int(df["wicket"].sum())
balls = int(df["faced"].sum())
legal = int(df["legal"].sum())
outs = int(df["outs"].sum())

kpis = {
    "seasons": int(df["year"].nunique()),
    "matches": int(df["matchId"].nunique()),
    "deliveries": len(df),
    "batting_runs": runs,
    "total_runs": int(df["total"].sum()),
    "bowler_wickets": wickets,
    "balls_faced": balls,
    "legal_balls": legal,
    "batting_average": round(runs / outs, 2) if outs else None,
    "strike_rate": round(100 * runs / balls, 2) if balls and not df["missing"].any() else None,
    "bowling_economy": round(6 * df["conceded"].sum() / legal, 2) if legal and not df["missing"].any() else None
}

with open(REPORTS / "kpis.json", "w") as f:
    json.dump(kpis, f, indent=4)

def save_chart(name):
    plt.tight_layout()
    plt.savefig(CHARTS / name, dpi=200, bbox_inches="tight")
    plt.close()

# Chart 1: Season-wise batting runs

season = df.groupby("year")["runs"].sum()

plt.figure(figsize=(12, 6))
plt.plot(season.index, season.values,
         color=navy, marker="o", linewidth=2.5)
plt.fill_between(season.index, season.values,
                 color=navy, alpha=0.08)
plt.title("IPL Season-wise Batting Runs")
plt.xlabel("Season")
plt.ylabel("Batting Runs")
plt.xticks(season.index, rotation=45)
plt.grid(axis="y", alpha=0.2)
save_chart("01_season_trend.png")

# Chart 2: Top 10 batsmen

batting = df.groupby("batsman")["runs"].sum()
batting = batting.nlargest(10).sort_values()

plt.figure(figsize=(11, 6))
bars = plt.barh(batting.index, batting.values,
                color=orange)
plt.bar_label(bars, padding=4)
plt.xlim(0, batting.max() * 1.15)
plt.title("IPL All-Time Top 10 Batsmen")
plt.xlabel("Batting Runs")
plt.ylabel("Player")
save_chart("02_top_batsmen.png")

# Chart 3: Top 10 bowlers

bowling = df.groupby("bowler")["wicket"].sum()
bowling = bowling.nlargest(10).sort_values()

plt.figure(figsize=(11, 6))
bars = plt.barh(bowling.index, bowling.values,
                color=purple)
plt.bar_label(bars, padding=4)
plt.xlim(0, bowling.max() * 1.15)
plt.title("IPL All-Time Top 10 Bowlers")
plt.xlabel("Bowler Wickets")
plt.ylabel("Player")
save_chart("03_top_bowlers.png")

# Chart 4: Scoring rate by match phase

df["phase"] = pd.cut(
    df["over"],
    bins=[-1, 5, 14, 19],
    labels=["Powerplay", "Middle", "Death"]
)

phase = df.groupby("phase", observed=True).agg(
    runs=("total", "sum"),
    legal_balls=("legal", "sum")
)

phase["run_rate"] = (
    6 * phase["runs"] /
    phase["legal_balls"].replace(0, float("nan"))
)

plt.figure(figsize=(9, 6))
bars = plt.bar(
    phase.index.astype(str),
    phase["run_rate"],
    color=[navy, orange, purple]
)
plt.bar_label(bars, fmt="%.2f", padding=4)
plt.ylim(0, phase["run_rate"].max() * 1.2)
plt.title("IPL Scoring Rate by Match Phase")
plt.xlabel("Match Phase")
plt.ylabel("Runs per Over")
save_chart("04_phase_analysis.png")

season.to_csv(REPORTS / "season_analysis.csv")
batting.to_csv(REPORTS / "top_batsmen.csv")
bowling.to_csv(REPORTS / "top_bowlers.csv")
phase.to_csv(REPORTS / "phase_analysis.csv")

print(json.dumps(kpis, indent=4))
print("Four analytical charts generated.")
print("Python analysis completed successfully.")
