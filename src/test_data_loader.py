
from datetime import date
from pathlib import Path

import yaml


def load_refund_scenarios(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Test data file not found: {file_path}"
        )

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            scenarios = yaml.safe_load(file)
    except yaml.YAMLError as error:
        raise ValueError(
            f"Invalid YAML syntax in {file_path}: {error}"
        ) from error

    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError(
            "Test data must contain a non-empty list of scenarios."
        )

    required_fields = {
        "data_id",
        "purchase_date",
        "request_date",
        "expected_decision",
    }

    allowed_decisions = {"APPROVED", "REJECTED"}
    seen_ids = set()

    for index, scenario in enumerate(scenarios, start=1):

        if not isinstance(scenario, dict):
            raise ValueError(
                f"Scenario {index} must be a YAML mapping."
            )

        missing_fields = required_fields - scenario.keys()

        if missing_fields:
            raise ValueError(
                f"Scenario {index} is missing fields: "
                f"{sorted(missing_fields)}"
            )

        data_id = scenario["data_id"]

        if not isinstance(data_id, str) or not data_id.strip():
            raise ValueError(
                f"Scenario {index} has an invalid data_id."
            )

        if data_id in seen_ids:
            raise ValueError(
                f"Duplicate scenario ID found: {data_id}"
            )

        seen_ids.add(data_id)

        for field in ("purchase_date", "request_date"):
            value = scenario[field]

            if not isinstance(value, str):
                raise ValueError(
                    f"{data_id}: {field} must be a date string."
                )

            try:
                date.fromisoformat(value)
            except ValueError as error:
                raise ValueError(
                    f"{data_id}: invalid {field}: {value}"
                ) from error

        if scenario["expected_decision"] not in allowed_decisions:
            raise ValueError(
                f"{data_id}: expected_decision must be "
                "APPROVED or REJECTED."
            )

    return scenarios


from datetime import date
from pathlib import Path

import yaml


def load_refund_scenarios(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Test data file not found: {file_path}"
        )

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            scenarios = yaml.safe_load(file)
    except yaml.YAMLError as error:
        raise ValueError(
            f"Invalid YAML syntax in {file_path}: {error}"
        ) from error

    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError(
            "Test data must contain a non-empty list of scenarios."
        )

    required_fields = {
        "data_id",
        "purchase_date",
        "request_date",
        "expected_decision",
    }

    allowed_decisions = {"APPROVED", "REJECTED"}
    seen_ids = set()

    for index, scenario in enumerate(scenarios, start=1):

        if not isinstance(scenario, dict):
            raise ValueError(
                f"Scenario {index} must be a YAML mapping."
            )

        missing_fields = required_fields - scenario.keys()

        if missing_fields:
            raise ValueError(
                f"Scenario {index} is missing fields: "
                f"{sorted(missing_fields)}"
            )

        data_id = scenario["data_id"]

        if not isinstance(data_id, str) or not data_id.strip():
            raise ValueError(
                f"Scenario {index} has an invalid data_id."
            )

        if data_id in seen_ids:
            raise ValueError(
                f"Duplicate scenario ID found: {data_id}"
            )

        seen_ids.add(data_id)

        for field in ("purchase_date", "request_date"):
            value = scenario[field]

            if not isinstance(value, str):
                raise ValueError(
                    f"{data_id}: {field} must be a date string."
                )

            try:
                date.fromisoformat(value)
            except ValueError as error:
                raise ValueError(
                    f"{data_id}: invalid {field}: {value}"
                ) from error

        if scenario["expected_decision"] not in allowed_decisions:
            raise ValueError(
                f"{data_id}: expected_decision must be "
                "APPROVED or REJECTED."
            )

    return scenarios
