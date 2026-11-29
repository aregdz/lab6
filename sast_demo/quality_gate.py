"""Проверка SAST-отчёта: при любой находке завершаем CI с кодом 1."""
import json
import sys
from collections import Counter
from pathlib import Path


def main():
    report_path = Path("bandit-report.json")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    findings = report.get("results", [])
    counts = Counter(item.get("issue_severity", "UNKNOWN") for item in findings)
    print(f"SAST findings: {len(findings)}")
    for severity in ("HIGH", "MEDIUM", "LOW"):
        print(f"{severity}: {counts.get(severity, 0)}")
    for item in findings:
        print(
            f"- {item['test_id']} [{item['issue_severity']}]: "
            f"{item['filename']}:{item['line_number']} - {item['issue_text']}"
        )
    if findings:
        print("QUALITY GATE: FAIL - detected security findings")
        return 1
    print("QUALITY GATE: PASS - no security findings detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
