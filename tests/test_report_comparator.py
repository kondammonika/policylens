
from src.report_comparator import compare_reports


def test_scenario_changes_from_fail_to_pass():

    previous_report = {
        "results": [
            {"scenario": "Refund test", "status": "FAIL"}
        ]
    }

    current_report = {
        "results": [
            {"scenario": "Refund test", "status": "PASS"}
        ]
    }

    result = compare_reports(previous_report, current_report)

    assert result["newly_passed"] == ["Refund test"]


def test_scenario_changes_from_pass_to_fail():

    previous_report = {
        "results": [
            {"scenario": "Refund test", "status": "PASS"}
        ]
    }

    current_report = {
        "results": [
            {"scenario": "Refund test", "status": "FAIL"}
        ]
    }

    result = compare_reports(previous_report, current_report)

    assert result["newly_failed"] == ["Refund test"]


def test_unchanged_scenario():

    previous_report = {
        "results": [
            {"scenario": "Refund test", "status": "PASS"}
        ]
    }

    current_report = {
        "results": [
            {"scenario": "Refund test", "status": "PASS"}
        ]
    }

    result = compare_reports(previous_report, current_report)

    assert result["unchanged"] == ["Refund test"]


def test_new_scenario_is_detected():

    previous_report = {"results": []}

    current_report = {
        "results": [
            {"scenario": "New refund test", "status": "PASS"}
        ]
    }

    result = compare_reports(previous_report, current_report)

    assert result["new_scenarios"] == ["New refund test"]
