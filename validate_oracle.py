import oracledb
import pandas as pd
import json
from pathlib import Path
from getpass import getpass

ROOT = Path(__file__).resolve().parent

expected = json.loads(
    (ROOT / "reports/kpis.json").read_text(
        encoding="utf-8-sig"
    )
)

password = getpass("Enter Oracle CRICKIII password: ")

results = []

with oracledb.connect(
    user="CRICKIII",
    password=password,
    dsn="localhost:1521/FREEPDB1"
) as conn:

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*),
               COUNT(DISTINCT match_id),
               COUNT(DISTINCT season),
               SUM(runs),
               SUM(total),
               SUM(wicket),
               SUM(faced),
               SUM(legal),
               ROUND(SUM(runs) /
                   NULLIF(SUM(outs), 0), 2),
               CASE WHEN MAX(missing) = 0 THEN
                   ROUND(100 * SUM(runs) /
                       NULLIF(SUM(faced), 0), 2)
               END,
               CASE WHEN MAX(missing) = 0 THEN
                   ROUND(6 * SUM(conceded) /
                       NULLIF(SUM(legal), 0), 2)
               END
        FROM deliveries
    """)

    metrics = [
        "deliveries", "matches", "seasons",
        "batting_runs", "total_runs",
        "bowler_wickets", "balls_faced",
        "legal_balls", "batting_average",
        "strike_rate", "bowling_economy"
    ]

    for metric, value in zip(metrics, cursor.fetchone()):
        actual = float(value) if value is not None else None
        target = expected[metric]

        passed = (
            actual == target
            if actual is None or target is None
            else abs(actual - target) < 0.000001
        )

        results.append({
            "test": metric,
            "python_value": target,
            "oracle_value": actual,
            "status": "PASS" if passed else "FAIL"
        })

    checks = {
        "Unique delivery IDs": """
            SELECT COUNT(*) - COUNT(DISTINCT delivery_id)
            FROM deliveries
        """,
        "Missing season references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_season s
                WHERE s.season = d.season
            )
        """,
        "Missing match references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_match m
                WHERE m.match_id = d.match_id
            )
        """,
        "Missing batsman references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_player p
                WHERE p.player_name = d.batsman
            )
        """,
        "Missing bowler references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_player p
                WHERE p.player_name = d.bowler
            )
        """,
        "Missing dismissed player references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE d.player_dismissed IS NOT NULL
            AND NOT EXISTS (
                SELECT 1 FROM dim_player p
                WHERE p.player_name = d.player_dismissed
            )
        """,
        "Missing batting team references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_team t
                WHERE t.team_name = d.batting_team
            )
        """,
        "Missing bowling team references": """
            SELECT COUNT(*) FROM deliveries d
            WHERE NOT EXISTS (
                SELECT 1 FROM dim_team t
                WHERE t.team_name = d.bowling_team
            )
        """,
        "Disabled or unvalidated constraints": """
            SELECT COUNT(*) FROM user_constraints
            WHERE table_name = 'DELIVERIES'
            AND (
                status <> 'ENABLED'
                OR validated <> 'VALIDATED'
            )
        """
    }

    for name, query in checks.items():
        cursor.execute(query)
        actual = cursor.fetchone()[0]

        results.append({
            "test": name,
            "python_value": 0,
            "oracle_value": actual,
            "status": "PASS" if actual == 0 else "FAIL"
        })

    for kind, target in [("P", 1), ("R", 7)]:
        cursor.execute("""
            SELECT COUNT(*) FROM user_constraints
            WHERE table_name = 'DELIVERIES'
            AND constraint_type = :kind
            AND status = 'ENABLED'
            AND validated = 'VALIDATED'
        """, kind=kind)

        actual = cursor.fetchone()[0]

        results.append({
            "test": "Constraint count " + kind,
            "python_value": target,
            "oracle_value": actual,
            "status": "PASS" if actual == target else "FAIL"
        })

report = pd.DataFrame(results)

report.to_csv(
    ROOT / "reports/oracle_validation.csv",
    index=False
)

print(report.to_string(index=False))

passed = int((report.status == "PASS").sum())
failed = int((report.status == "FAIL").sum())

print(f"\nTotal tests: {len(report)}")
print(f"PASS: {passed}")
print(f"FAIL: {failed}")

if failed:
    raise SystemExit(1)
