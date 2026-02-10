"""Simple data quality checks for the demo HR dataset.

Run:
  python scripts/data_quality_checks.py
"""

from pathlib import Path
import pandas as pd

def main() -> None:
    base = Path(__file__).resolve().parents[1]
    emp = pd.read_csv(base / "data" / "Employee.csv")

    report = []
    report.append(f"Rows: {len(emp)}")

    dup = emp["personIdExternal"].duplicated().sum()
    report.append(f"Duplicate personIdExternal rows: {dup}")

    missing_location = emp["location"].isna().sum()
    report.append(f"Missing location values: {missing_location}")

    emp["hireDate"] = pd.to_datetime(emp["hireDate"], errors="coerce")
    emp["terminationDate"] = pd.to_datetime(emp["terminationDate"], errors="coerce")
    bad_dates = ((~emp["terminationDate"].isna()) & (emp["terminationDate"] < emp["hireDate"])).sum()
    report.append(f"terminationDate < hireDate rows: {bad_dates}")

    fte_bad = ((emp["fte"] <= 0) | (emp["fte"] > 1.0)).sum()
    report.append(f"FTE outside (0,1]: {fte_bad}")

    print("DATA QUALITY REPORT")
    print("-" * 40)
    for line in report:
        print(line)

if __name__ == "__main__":
    main()
