
from pathlib import Path

import pytest

from src.refund_evaluator import evaluate_refund
from src.test_data_loader import load_refund_scenarios


test_data_file = Path("test_data/refund_scenarios.yaml")

refund_scenarios = load_refund_scenarios(test_data_file)


@pytest.mark.parametrize(
    "scenario",
    refund_scenarios,
    ids=[scenario["data_id"] for scenario in refund_scenarios],
)
def test_refund_scenarios_from_test_data(policies, scenario):

    result = evaluate_refund(
        policies=policies,
        policy_id="REFUND-001",
        purchase_date=scenario["purchase_date"],
        refund_request_date=scenario["request_date"],
    )

    assert result["decision"] == scenario["expected_decision"], (
        f"{scenario['data_id']}: "
        f"expected {scenario['expected_decision']}, "
        f"but got {result['decision']}"
    )
