import json
from pathlib import Path


def compare_reports(previous_report, current_report):
	"""Compare scenario results between two execution reports."""

	previous_results = {
		item["scenario"]: item["status"]
		for item in previous_report["results"]
	}

	current_results = {
		item["scenario"]: item["status"]
		for item in current_report["results"]
	}

	comparison = {
		"newly_passed": [],
		"newly_failed": [],
		"unchanged": [],
		"new_scenarios": [],
		"removed_scenarios": [],
	}

	for scenario, current_status in current_results.items():
		if scenario not in previous_results:
			comparison["new_scenarios"].append(scenario)
		else:
			previous_status = previous_results[scenario]

			if previous_status == "FAIL" and current_status == "PASS":
				comparison["newly_passed"].append(scenario)
			elif previous_status == "PASS" and current_status == "FAIL":
				comparison["newly_failed"].append(scenario)
			else:
				comparison["unchanged"].append(scenario)

	for scenario in previous_results:
		if scenario not in current_results:
			comparison["removed_scenarios"].append(scenario)

	return comparison


def compare_latest_reports(reports_folder="reports"):
	"""Find and compare the two latest execution reports."""

	report_files = sorted(
		Path(reports_folder).glob("execution_report_*.json"),
		key=lambda file: file.stat().st_mtime,
	)

	if len(report_files) < 2:
		raise ValueError("At least two execution reports are required.")

	with open(report_files[-2], "r", encoding="utf-8") as file:
		previous_report = json.load(file)

	with open(report_files[-1], "r", encoding="utf-8") as file:
		current_report = json.load(file)

	return compare_reports(previous_report, current_report)
