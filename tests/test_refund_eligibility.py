import pytest

from src.refund_evaluator import evaluate_refund


@pytest.mark.parametrize(
    "purchase_date, request_date, expected",
    [
        ("2026-11-01", "2026-11-01", "APPROVED"),
        ("2026-11-01", "2026-11-08", "APPROVED"),
        ("2026-11-01", "2026-11-14", "APPROVED"),
        ("2026-11-01", "2026-11-15", "APPROVED"),
        ("2026-11-01", "2026-11-16", "REJECTED"),
        ("2026-11-10", "2026-11-05", "REJECTED"),
    ],
)
def test_refund_eligibility(
    policies, purchase_date, request_date, expected
):
    result = evaluate_refund(
        policies=policies,
        policy_id="REFUND-001",
        purchase_date=purchase_date,
        refund_request_date=request_date,
    )

    assert result["decision"] == expected, result

@pytest.mark.parametrize(
    "purchase_date, request_date, expected_reason",
    [
        ("invalid-date", "2026-11-05", "Invalid date format"),
        ("2026-11-10", "2026-11-05", "PURCHASE_DATE_AFTER_REQUEST_DATE"),
        (None, "2026-11-05", "Date must be provided"),
    ],
)
def test_invalid_refund_dates(
    policies, purchase_date, request_date, expected_reason
):
    result = evaluate_refund(
        policies=policies,
        policy_id="REFUND-001",
        purchase_date=purchase_date,
        refund_request_date=request_date,
    )

    assert result["decision"] == "REJECTED"
    assert expected_reason in result["reason"]

@pytest.mark.parametrize(
    "policy_changes, expected_reason",
    [
        ({"refund_allowed": False}, "REFUND_NOT_ALLOWED"),
        ({"refund_allowed": "true"}, "REFUND_NOT_ALLOWED"),
        ({"eligibility_window_days": "14"}, "INVALID_ELIGIBILITY_WINDOW"),
        ({"eligibility_window_days": -1}, "INVALID_ELIGIBILITY_WINDOW"),
    ],
)
def test_invalid_policy_configuration(
    policies, policy_changes, expected_reason
):
    test_policies = [policy.copy() for policy in policies]

    active_policy = next(
        policy for policy in test_policies
        if policy["status"] == "active"
    )

    active_policy.update(policy_changes)

    result = evaluate_refund(
        policies=test_policies,
        policy_id="REFUND-001",
        purchase_date="2026-11-01",
        refund_request_date="2026-11-05",
    )

    assert result["decision"] == "REJECTED"
    assert expected_reason in result["reason"]