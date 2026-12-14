import csv
import getpass
import oracledb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

columns = [
    "match_id", "season", "inning", "over_no",
    "ball", "batsman", "bowler", "batting_team",
    "bowling_team", "player_dismissed", "runs",
    "total", "faced", "legal", "outs", "wicket",
    "conceded", "missing"
]

expected_headers = [
    "matchId", "year", "inning", "over",
    "ball", "batsman", "bowler", "batting_team",
    "bowling_team", "player_dismissed", "runs",
    "total", "faced", "legal", "outs", "wicket",
    "conceded", "missing"
]

rows = []

with open(
    ROOT / "data/cleaned.csv",
    encoding="utf-8-sig",
    newline=""
) as f:

    reader = csv.reader(f)

    if next(reader) != expected_headers:
        raise ValueError("Unexpected CSV headers")

    for row in reader:
        if len(row) != 18:
            raise ValueError("Invalid row length")

        for i in [0, 1, 2, 3, 4, 10, 11, 12, 13, 14, 15]:
            row[i] = None if i in (3, 4) and not row[i].strip() else int(float(row[i])) if i in (3, 4) else int(row[i])

        row[16] = float(row[16])

        if row[17].lower() not in ("true", "false", "0", "1"):
            raise ValueError("Invalid missing indicator")

        row[17] = int(row[17].lower() in ("true", "1"))
        row[9] = row[9] or None

        rows.append(tuple(row))

if not rows:
    raise ValueError("Cleaned dataset is empty")

seasons = sorted({r[1] for r in rows})
matches = sorted({r[0] for r in rows})

players = sorted(
    {r[5] for r in rows}
    | {r[6] for r in rows}
    | {r[9] for r in rows if r[9]}
)

teams = sorted(
    {r[7] for r in rows}
    | {r[8] for r in rows}
)

password = getpass.getpass("Oracle CRICKIII password: ")

with oracledb.connect(
    user="CRICKIII",
    password=password,
    dsn="localhost:1521/FREEPDB1"
) as conn:

    try:
        with conn.cursor() as cur:

            def merge_dimension(table, column, values):
                sql = f"""
                    MERGE INTO {table} t
                    USING (SELECT :1 AS val FROM dual) s
                    ON (t.{column} = s.val)
                    WHEN NOT MATCHED THEN
                    INSERT ({column}) VALUES (s.val)
                """

                cur.executemany(
                    sql, [(v,) for v in values]
                )

            merge_dimension("dim_season", "season", seasons)
            merge_dimension("dim_match", "match_id", matches)
            merge_dimension("dim_player", "player_name", players)
            merge_dimension("dim_team", "team_name", teams)

            cur.execute("DELETE FROM deliveries")

            sql = (
                "INSERT INTO deliveries ("
                + ",".join(columns)
                + ") VALUES ("
                + ",".join(
                    ":" + str(i) for i in range(1, 19)
                )
                + ")"
            )

            for start in range(0, len(rows), 5000):
                cur.executemany(
                    sql, rows[start:start + 5000]
                )

            cur.execute("""
                SELECT COUNT(*), SUM(runs), SUM(wicket)
                FROM deliveries
            """)

            actual = cur.fetchone()

            expected = (
                len(rows),
                sum(r[10] for r in rows),
                sum(r[15] for r in rows)
            )

            if actual != expected:
                raise ValueError("Data reconciliation failed")

        conn.commit()
        print("Oracle data loaded successfully")
        print("Deliveries:", expected[0])
        print("Batting runs:", expected[1])
        print("Wickets:", expected[2])

    except Exception:
        conn.rollback()
        print("Loading failed. Transaction rolled back.")
        raise
