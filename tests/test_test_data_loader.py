import pytest
import yaml

from src.test_data_loader import load_refund_scenarios


def write_yaml(tmp_path, data):
	file_path = tmp_path / "test_data.yaml"
	file_path.write_text(
		yaml.safe_dump(data),
		encoding="utf-8",
	)
	return file_path


def valid_scenario():
	return [
		{
			"data_id": "D01",
			"purchase_date": "2026-11-01",
			"request_date": "2026-11-06",
			"expected_decision": "APPROVED",
		}
	]


def test_valid_test_data_is_loaded(tmp_path):
	file_path = write_yaml(tmp_path, valid_scenario())

	result = load_refund_scenarios(file_path)

	assert len(result) == 1
	assert result[0]["data_id"] == "D01"


def test_missing_required_field_is_rejected(tmp_path):
	data = valid_scenario()
	del data[0]["purchase_date"]

	file_path = write_yaml(tmp_path, data)

	with pytest.raises(ValueError, match="missing fields"):
		load_refund_scenarios(file_path)


def test_invalid_date_is_rejected(tmp_path):
	data = valid_scenario()
	data[0]["purchase_date"] = "not-a-date"

	file_path = write_yaml(tmp_path, data)

	with pytest.raises(ValueError, match="invalid purchase_date"):
		load_refund_scenarios(file_path)


def test_duplicate_scenario_ids_are_rejected(tmp_path):
	data = valid_scenario()
	data.append(valid_scenario()[0])

	file_path = write_yaml(tmp_path, data)

	with pytest.raises(ValueError, match="Duplicate scenario ID"):
		load_refund_scenarios(file_path)


def test_invalid_expected_decision_is_rejected(tmp_path):
	data = valid_scenario()
	data[0]["expected_decision"] = "MAYBE"

	file_path = write_yaml(tmp_path, data)

	with pytest.raises(ValueError, match="expected_decision"):
		load_refund_scenarios(file_path)
