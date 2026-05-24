from datetime import datetime
from typing import List
from tasks.validate import TaskResult
import os

def send_notification(results: List[TaskResult], manifest: dict) -> None:
    """Notify: Log pipeline completion summary."""
    print("  [NOTIFY] Sending pipeline completion report...")

    failed  = [r for r in results if not r.passed]
    status  = "SUCCESS" if not failed else "FAILED"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = f"""
========================================
  PIPELINE COMPLETION REPORT
========================================
  Timestamp  : {timestamp}
  Status     : {status}
  Rows Loaded: {manifest.get('rows_loaded', 'N/A')}
  Regions    : {', '.join(manifest.get('regions', []))}

  Validation Results:
"""
    for r in results:
        icon = "PASS" if r.passed else "FAIL"
        report += f"    [{icon}] {r.rule}\n"
        report += f"           {r.details}\n"

    report += f"""
  Failed Rules: {len(failed)}
========================================
"""
    print(report)

    # Save report to logs
    os.makedirs("logs", exist_ok=True)
    log_file = f"logs/pipeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    with open(log_file, "w") as f:
        f.write(report)
    print(f"  [NOTIFY] Report saved to {log_file}")