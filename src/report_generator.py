import json
from pathlib import Path
from datetime import datetime


def build_execution_report(execution_results):
	total_scenarios = len(execution_results)
	passed = sum(1 for result in execution_results if result["status"] == "PASS")
	failed = total_scenarios - passed
	pass_percentage = passed / total_scenarios * 100 if total_scenarios else 0

	return {
		"project": "PolicyLens AI",
		"execution_time": datetime.now().isoformat(timespec="seconds"),
		"total_scenarios": total_scenarios,
		"passed": passed,
		"failed": failed,
		"pass_percentage": round(pass_percentage, 2),
		"overall_result": "PASS" if failed == 0 else "FAIL",
		"results": execution_results,
	}


def save_execution_report(report, reports_folder="reports"):
	reports_path = Path(reports_folder)
	reports_path.mkdir(parents=True, exist_ok=True)

	timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
	report_file = reports_path / f"execution_report_{timestamp}.json"

	with open(report_file, "w", encoding="utf-8") as file:
		json.dump(report, file, indent=4)

	return report_file
