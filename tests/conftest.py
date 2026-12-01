import pytest

from src.policy_loader import load_policy_file


@pytest.fixture(scope="session")
def policies():
	return load_policy_file("policies")
