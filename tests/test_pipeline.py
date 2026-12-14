import unittest
import pandas as pd
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PipelineTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.raw = pd.read_csv(
            ROOT / "data/deliveries_updated_ipl_upto_2025.csv"
        )
        cls.matches = pd.read_csv(
            ROOT / "data/matches_updated_ipl_upto_2025.csv"
        )
        cls.clean = pd.read_csv(ROOT / "data/cleaned.csv")
        cls.report = json.loads(
            (ROOT / "docs/reconciliation.json").read_text()
        )

    def test_unique_match_ids(self):
        self.assertTrue(self.matches.matchId.is_unique)

    def test_no_exact_duplicates(self):
        self.assertEqual(self.clean.duplicated().sum(), 0)

    def test_required_fields(self):
        cols = [
            "matchId", "year", "inning", "over", "ball",
            "batsman", "bowler", "batting_team", "bowling_team"
        ]
        self.assertEqual(self.clean[cols].isna().sum().sum(), 0)

    def test_match_references(self):
        self.assertTrue(
            self.clean.matchId.isin(self.matches.matchId).all()
        )

    def test_nonnegative_values(self):
        cols = ["runs", "total", "conceded"]
        self.assertTrue((self.clean[cols] >= 0).all().all())

    def test_binary_indicators(self):
        for col in ["faced", "legal", "outs", "wicket"]:
            self.assertTrue(self.clean[col].isin([0, 1]).all())

    def test_innings_scope(self):
        self.assertTrue(self.clean.inning.isin([1, 2]).all())

    def test_over_range(self):
        self.assertTrue(self.clean.over.between(0, 19).all())

    def test_season_range(self):
        self.assertEqual(
            set(self.clean.year.unique()),
            set(range(2008, 2026))
        )

    def test_row_reconciliation(self):
        expected = self.raw.drop_duplicates()
        expected = expected[expected.inning <= 2]
        self.assertEqual(len(self.clean), len(expected))

    def test_runs_reconciliation(self):
        expected = self.raw.drop_duplicates()
        expected = expected[expected.inning <= 2]
        self.assertEqual(
            self.clean.runs.sum(),
            expected.batsman_runs.sum()
        )

    def test_wickets_reconciliation(self):
        expected = self.raw.drop_duplicates()
        expected = expected[expected.inning <= 2]
        kinds = [
            "caught", "bowled", "lbw", "caught and bowled",
            "stumped", "hit wicket"
        ]
        self.assertEqual(
            self.clean.wicket.sum(),
            expected.dismissal_kind.isin(kinds).sum()
        )

    def test_total_runs_consistency(self):
        self.assertTrue(
            (self.clean.total >= self.clean.runs).all()
        )

    def test_legal_ball_consistency(self):
        self.assertTrue(
            (self.clean.legal <= self.clean.faced).all()
        )

    def test_wicket_consistency(self):
        self.assertTrue(
            (self.clean.wicket <= self.clean.outs).all()
        )

    def test_report_consistency(self):
        actual = {
            "cleaned": len(self.clean),
            "matches": self.clean.matchId.nunique(),
            "seasons": self.clean.year.nunique(),
            "runs": self.clean.runs.sum(),
            "wickets": self.clean.wicket.sum(),
            "legal_balls": self.clean.legal.sum(),
            "balls_faced": self.clean.faced.sum()
        }
        for key, value in actual.items():
            self.assertEqual(value, self.report[key], key)

    def test_batting_and_bowling_teams(self):
        self.assertTrue(
            (self.clean.batting_team !=
             self.clean.bowling_team).all()
        )

if __name__ == "__main__":
    unittest.main()
