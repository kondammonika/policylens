import json

from src.report_generator import (
	build_execution_report,
	save_execution_report,
)


def test_report_calculates_all_passed_scenarios():

	results = [
		{"scenario": "Scenario 1", "status": "PASS"},
		{"scenario": "Scenario 2", "status": "PASS"},
	]

	report = build_execution_report(results)

	assert report["total_scenarios"] == 2
	assert report["passed"] == 2
	assert report["failed"] == 0
	assert report["pass_percentage"] == 100
	assert report["overall_result"] == "PASS"


def test_report_calculates_failed_scenarios():

	results = [
		{"scenario": "Scenario 1", "status": "PASS"},
		{"scenario": "Scenario 2", "status": "FAIL"},
	]

	report = build_execution_report(results)

	assert report["total_scenarios"] == 2
	assert report["passed"] == 1
	assert report["failed"] == 1
	assert report["pass_percentage"] == 50
	assert report["overall_result"] == "FAIL"


def test_report_handles_empty_results():

	report = build_execution_report([])

	assert report["total_scenarios"] == 0
	assert report["passed"] == 0
	assert report["failed"] == 0
	assert report["pass_percentage"] == 0
	assert report["overall_result"] == "PASS"


def test_report_is_saved_as_json(tmp_path):

	results = [
		{"scenario": "Scenario 1", "status": "PASS"},
	]

	report = build_execution_report(results)

	report_file = save_execution_report(
		report,
		reports_folder=tmp_path,
	)

	assert report_file.exists()

	with open(report_file, "r", encoding="utf-8") as file:
		saved_report = json.load(file)

	assert saved_report["total_scenarios"] == 1
	assert saved_report["passed"] == 1
	assert saved_report["overall_result"] == "PASS"
