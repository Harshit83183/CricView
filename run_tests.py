import unittest
import csv
from pathlib import Path

records = []

class ReportResult(unittest.TextTestResult):

    def addSuccess(self, test):
        super().addSuccess(test)
        records.append([test.id(), "PASS", ""])

    def addFailure(self, test, err):
        super().addFailure(test, err)
        records.append([test.id(), "FAIL", str(err[1])])

    def addError(self, test, err):
        super().addError(test, err)
        records.append([test.id(), "ERROR", str(err[1])])

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        records.append([test.id(), "SKIP", reason])

suite = unittest.defaultTestLoader.discover(".")
runner = unittest.TextTestRunner(
    verbosity=2,
    resultclass=ReportResult
)
result = runner.run(suite)

Path("reports").mkdir(exist_ok=True)

with open("reports/test_results.csv", "w",
          newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["test", "status", "details"])
    writer.writerows(records)

print("\nTotal tests:", result.testsRun)
print("Passed:", sum(r[1] == "PASS" for r in records))
print("Failures:", len(result.failures))
print("Errors:", len(result.errors))
print("Report: reports/test_results.csv")

raise SystemExit(0 if result.wasSuccessful() else 1)
