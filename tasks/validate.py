import pandas as pd
from dataclasses import dataclass
from typing import List

@dataclass
class TaskResult:
    rule: str
    passed: bool
    details: str

def validate_output(path: str) -> List[TaskResult]:
    """Validate: Run data quality checks on processed output."""
    print("  [VALIDATE] Running data quality checks...")
    df = pd.read_csv(path)
    results = []

    # Rule 1: Not empty
    results.append(TaskResult(
        rule="output_not_empty",
        passed=len(df) > 0,
        details=f"{len(df)} rows in output"
    ))

    # Rule 2: No nulls in key columns
    null_count = df[["region", "product", "total_revenue"]].isnull().sum().sum()
    results.append(TaskResult(
        rule="no_nulls_in_key_columns",
        passed=null_count == 0,
        details=f"{null_count} nulls found"
    ))

    # Rule 3: All revenues positive
    neg = (df["total_revenue"] <= 0).sum()
    results.append(TaskResult(
        rule="revenue_positive",
        passed=neg == 0,
        details=f"{neg} non-positive revenue rows"
    ))

    # Rule 4: Expected regions present
    expected = {"North", "South", "East", "West"}
    found    = set(df["region"].unique())
    missing  = expected - found
    results.append(TaskResult(
        rule="all_regions_present",
        passed=len(missing) == 0,
        details=f"Missing regions: {missing if missing else 'None'}"
    ))

    for r in results:
        icon = "OK" if r.passed else "!!"
        print(f"    [{icon}] {r.rule}: {r.details}")

    failed = [r for r in results if not r.passed]
    print(f"  [VALIDATE] Done — {len(results)-len(failed)}/{len(results)} passed")
    return results