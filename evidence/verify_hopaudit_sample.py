"""Independent consistency checks for HopAudit's illustrative report.

This is a public evidence checker, not HopAudit's private implementation.
It uses only the Python standard library and never accesses the network.
"""
import copy
import json
from pathlib import Path

def check_report(report):
    row = report["first"]
    issues = {issue["code"]: issue for issue in row["issues"]}
    redirects = row["redirects"]
    return {
        "demo_data": report["demo"] is True,
        "response_success": row["status"] == 200,
        "redirect_count": row["redirectCount"] == len(redirects) == 2,
        "redirect_continuity": (
            redirects[0]["url"] == row["requestedUrl"]
            and all(a["to"] == b["url"] for a, b in zip(redirects, redirects[1:]))
            and redirects[-1]["to"] == row["url"]
        ),
        "noindex_detected": row["signals"]["noindex"] and "noindex" in row["signals"]["robots"] and issues.get("noindex", {}).get("severity") == "error",
        "missing_description": row["signals"]["description"] == "" and row["signals"]["descriptionLength"] == 0 and "missing_description" in issues,
        "missing_h1": row["signals"]["h1"] == [] and "missing_h1" in issues,
        "canonical_mismatch": row["signals"]["canonical"] != row["url"] and "different_canonical" in issues,
    }

def main():
    source = Path(__file__).with_name("hopaudit-sample.json")
    report = json.loads(source.read_text(encoding="utf-8"))
    checks = check_report(report)
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    if not all(checks.values()):
        raise SystemExit("Sample consistency check failed")
    corrupted = copy.deepcopy(report)
    corrupted["first"]["redirectCount"] += 1
    if check_report(corrupted)["redirect_count"]:
        raise SystemExit("Negative control failed")
    print("PASS negative control: incorrect redirect count rejected")
    print(f"{len(checks) + 1}/{len(checks) + 1} checks passed")

if __name__ == "__main__":
    main()
