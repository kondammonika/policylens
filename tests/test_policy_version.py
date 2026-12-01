import pytest

from src.policy_loader import load_policy_file
from src.refund_evaluator import select_active_policy


policies = load_policy_file("policies")


def test_single_active_policy():
	policy = select_active_policy(policies, "REFUND-001")
	assert policy["version"] == 2


def test_no_active_policy():
	inactive_policies = [
		{**policy, "status": "inactive"}
		for policy in policies
	]

	with pytest.raises(ValueError) as error:
		select_active_policy(inactive_policies, "REFUND-001")

	assert str(error.value) == "NO_ACTIVE_POLICY"


def test_multiple_active_policies():
	multiple_active = [
		{**policy, "status": "active"}
		for policy in policies
	]

	with pytest.raises(ValueError) as error:
		select_active_policy(multiple_active, "REFUND-001")

	assert str(error.value) == "MULTIPLE_ACTIVE_POLICIES"
