
import json
from pathlib import Path
from datetime import datetime

from src.policy_loader import load_policy_file
from src.report_comparator import compare_latest_reports
from src.refund_evaluator import evaluate_refund
from src.policy_validator import validate_policy, validate_policies 
from src.test_data_loader import load_refund_scenarios

from src.report_generator import (
    build_execution_report,
    save_execution_report,
)


# STEP 1: Load policies
policies = load_policy_file("policies")

print("Total policies loaded:", len(policies))


# STEP 2: Display loaded policies
for policy in policies:
    print(
        "Policy ID:", policy["policy_id"],
        "| Version:", policy["version"],
        "| Status:", policy["status"]
    )


# STEP 3: Validate individual policies
print("\nValidating individual policies...")

validation_errors = []

for index, policy in enumerate(policies):
    errors = validate_policy(policy)

    for error in errors:
        validation_errors.append(
            f"Policy {index + 1}: {error}"
        )


# STEP 4: Validate relationships between policy versions
cross_validation_errors = validate_policies(policies)

validation_errors.extend(cross_validation_errors)


# STEP 5: Stop execution if validation fails
if validation_errors:
    print("\nPOLICY VALIDATION FAILED")

    for error in validation_errors:
        print("-", error)

    raise SystemExit(1)

print("Policy validation successful!")


# STEP 6: Load refund scenarios from YAML

print("\nLoading data-driven refund scenarios...")

data_file = Path("test_data/refund_scenarios.yaml")

test_scenarios = load_refund_scenarios(data_file)

print("Total data-driven scenarios loaded:", len(test_scenarios))


# STEP 7: Execute all refund scenarios

print("\nExecuting refund scenarios...")

total_scenarios = len(test_scenarios)
passed_scenarios = 0
failed_scenarios = 0

execution_results = []

for scenario in test_scenarios:

    result = evaluate_refund(
        policies=policies,
        policy_id="REFUND-001",
        purchase_date=scenario["purchase_date"],
        refund_request_date=scenario["request_date"]
    )

    actual = result["decision"]

    status = (
        "PASS"
        if actual == scenario["expected_decision"]
        else "FAIL"
    )

    if status == "PASS":
        passed_scenarios += 1
    else:
        failed_scenarios += 1

    execution_record = {
        "scenario": scenario["data_id"],
        "source": "YAML",
        "data_id": scenario["data_id"],
        "policy_id": "REFUND-001",
        "purchase_date": scenario["purchase_date"],
        "request_date": scenario["request_date"],
        "expected": scenario["expected_decision"],
        "actual": actual,
        "status": status,
        "reason": result["reason"]
    }

    execution_results.append(execution_record)

    print(f"\nScenario: {scenario['data_id']}")
    print(f"Expected: {scenario['expected_decision']}")
    print(f"Actual: {actual}")
    print(f"Test Status: {status}")
    print(f"Reason: {result['reason']}")

# STEP 9: Execution summary
print("\n" + "=" * 45)
print("POLICYLENS AI - EXECUTION SUMMARY")
print("=" * 45)

print("Total Scenarios:", total_scenarios)
print("Passed:", passed_scenarios)
print("Failed:", failed_scenarios)

pass_percentage = (
    passed_scenarios / total_scenarios * 100
    if total_scenarios > 0
    else 0
)

print(f"Pass Percentage: {pass_percentage:.2f}%")

if failed_scenarios == 0:
    print("Overall Result: PASS")
else:
    print("Overall Result: FAIL")

print("=" * 45)


# STEP 9: Generate JSON execution report

report = build_execution_report(execution_results)

reports_folder = Path("reports")

report_file = save_execution_report(
    report,
    reports_folder=reports_folder,
)

print("\nJSON report generated successfully!")
print("Report location:", report_file)

# STEP 11: Compare execution history

print("\nComparing execution history...")

try:
    comparison = compare_latest_reports("reports")

    print("\nPOLICYLENS AI - REGRESSION COMPARISON")
    print("=" * 45)

    for category, scenarios in comparison.items():
        print(f"{category}: {scenarios}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    comparison_file = (
        reports_folder / f"comparison_report_{timestamp}.json"
    )

    with open(comparison_file, "w", encoding="utf-8") as file:
        json.dump(comparison, file, indent=4)

    print("\nComparison report generated!")
    print("Report location:", comparison_file)

except ValueError as error:
    print("\nComparison skipped:", error)

