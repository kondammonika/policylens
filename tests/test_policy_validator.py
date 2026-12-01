import pytest
from src.policy_validator import validate_policy, validate_policies
from src.policy_validator import validate_policy


def test_existing_policies_are_valid(policies):
	for policy in policies:
		errors = validate_policy(policy)
		assert errors == [], errors


@pytest.mark.parametrize(
	"field, value, expected_error",
	[
		("version", 0, "INVALID_POLICY_VERSION"),
		("version", "2", "INVALID_POLICY_VERSION"),
		("status", "pending", "INVALID_POLICY_STATUS"),
		("effective_from", "invalid-date", "INVALID_EFFECTIVE_FROM_DATE"),
		("effective_until", "2026-10-01", "INVALID_POLICY_EFFECTIVE_PERIOD"),
		("eligibility_window_days", "14", "INVALID_ELIGIBILITY_WINDOW"),
		("eligibility_window_days", -1, "INVALID_ELIGIBILITY_WINDOW"),
		("refund_allowed", "true", "INVALID_REFUND_ALLOWED_TYPE"),
		("calculation", "business_days", "UNSUPPORTED_CALCULATION_METHOD"),
		("policy_name", "", "INVALID_POLICY_NAME"),
	],
)
def test_invalid_policy_values(policies, field, value, expected_error):
	policy = next(
		item.copy()
		for item in policies
		if item["status"] == "active"
	)

	policy[field] = value
	errors = validate_policy(policy)

	assert expected_error in errors


def test_missing_required_field(policies):
	policy = next(
		item.copy()
		for item in policies
		if item["status"] == "active"
	)

	del policy["policy_id"]
	errors = validate_policy(policy)

	assert "MISSING_REQUIRED_FIELD: policy_id" in errors


def test_duplicate_policy_versions_are_rejected(policies):
    test_policies = [policy.copy() for policy in policies]

    duplicate = next(
        policy.copy()
        for policy in test_policies
        if policy["version"] == 2
    )

    test_policies.append(duplicate)

    errors = validate_policies(test_policies)

    assert "DUPLICATE_POLICY_VERSION: REFUND-001" in errors


def test_policy_without_active_version_is_rejected(policies):
    test_policies = [policy.copy() for policy in policies]

    for policy in test_policies:
        policy["status"] = "inactive"

    errors = validate_policies(test_policies)

    assert "INVALID_ACTIVE_VERSION_COUNT: REFUND-001" in errors


def test_multiple_active_versions_are_rejected(policies):
    test_policies = [policy.copy() for policy in policies]

    for policy in test_policies:
        policy["status"] = "active"

    errors = validate_policies(test_policies)

    assert "INVALID_ACTIVE_VERSION_COUNT: REFUND-001" in errors


def test_overlapping_policy_dates_are_rejected(policies):
    test_policies = [policy.copy() for policy in policies]

    # Extend version 1 into version 2's effective period
    version_1 = next(
        policy for policy in test_policies
        if policy["version"] == 1
    )

    version_1["effective_until"] = "2026-11-15"

    errors = validate_policies(test_policies)

    assert any(
        error.startswith("OVERLAPPING_POLICY_EFFECTIVE_DATES")
        for error in errors
    )