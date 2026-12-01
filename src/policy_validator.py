
from datetime import date, datetime


def validate_policy(policy):
    """Validate the structure and values of one policy."""

    errors = []

    if not isinstance(policy, dict):
        return ["POLICY_MUST_BE_A_DICTIONARY"]

    # 1. Check required fields
    required_fields = [
        "policy_id",
        "policy_name",
        "version",
        "status",
        "effective_from",
        "effective_until",
        "eligibility_window_days",
        "refund_allowed",
        "calculation",
    ]

    for field in required_fields:
        if field not in policy:
            errors.append(f"MISSING_REQUIRED_FIELD: {field}")

    # Stop further checks if required fields are missing
    if errors:
        return errors

    # 2. Validate policy ID
    if not isinstance(policy["policy_id"], str) or not policy["policy_id"].strip():
        errors.append("INVALID_POLICY_ID")

    # 3. Validate policy name
    if not isinstance(policy["policy_name"], str) or not policy["policy_name"].strip():
        errors.append("INVALID_POLICY_NAME")

    # 4. Validate version
    if type(policy["version"]) is not int or policy["version"] <= 0:
        errors.append("INVALID_POLICY_VERSION")

    # 5. Validate status
    if policy["status"] not in ["active", "inactive", "superseded"]:
        errors.append("INVALID_POLICY_STATUS")

    # 6. Validate effective dates
    def is_valid_date(value):
        if isinstance(value, datetime):
            return False

        if isinstance(value, date):
            return True

        if not isinstance(value, str):
            return False

        try:
            date.fromisoformat(value)
            return True
        except ValueError:
            return False

    effective_from = policy["effective_from"]
    effective_until = policy["effective_until"]

    if not is_valid_date(effective_from):
        errors.append("INVALID_EFFECTIVE_FROM_DATE")

    if effective_until is not None and not is_valid_date(effective_until):
        errors.append("INVALID_EFFECTIVE_UNTIL_DATE")

    if is_valid_date(effective_from) and is_valid_date(effective_until):
        if date.fromisoformat(str(effective_from)) > date.fromisoformat(str(effective_until)):
            errors.append("INVALID_POLICY_EFFECTIVE_PERIOD")

    # 7. Validate eligibility window
    window = policy["eligibility_window_days"]

    if type(window) is not int or window < 0:
        errors.append("INVALID_ELIGIBILITY_WINDOW")

    # 8. Validate refund permission
    if type(policy["refund_allowed"]) is not bool:
        errors.append("INVALID_REFUND_ALLOWED_TYPE")

    # 9. Validate calculation method
    if policy["calculation"] != "calendar_days":
        errors.append("UNSUPPORTED_CALCULATION_METHOD")

    return errors

def validate_policies(policies):
    """Validate relationships between multiple policy versions."""

    errors = []
    policy_groups = {}

    if not isinstance(policies, list):
        return ["POLICIES_MUST_BE_A_LIST"]

    # Group policies by policy_id
    for policy in policies:
        if not isinstance(policy, dict):
            continue

        policy_id = policy.get("policy_id")

        if isinstance(policy_id, str) and policy_id.strip():
            policy_groups.setdefault(policy_id, []).append(policy)

    # Validate each policy group
    for policy_id, versions in policy_groups.items():

        # 1. Check duplicate version numbers
        version_numbers = [
            p["version"]
            for p in versions
            if type(p.get("version")) is int
        ]

        if len(version_numbers) != len(set(version_numbers)):
            errors.append(
                f"DUPLICATE_POLICY_VERSION: {policy_id}"
            )

        # 2. Check exactly one active version
        active_versions = [
            p for p in versions
            if p.get("status") == "active"
        ]

        if len(active_versions) != 1:
            errors.append(
                f"INVALID_ACTIVE_VERSION_COUNT: {policy_id}"
            )

        # 3. Check overlapping effective dates
        valid_versions = []

        for policy in versions:
            try:
                start = date.fromisoformat(
                    str(policy["effective_from"])
                )

                end_value = policy["effective_until"]

                end = (
                    date.max
                    if end_value is None
                    else date.fromisoformat(str(end_value))
                )

                if start <= end:
                    valid_versions.append((policy, start, end))

            except (KeyError, TypeError, ValueError):
                continue

        for i in range(len(valid_versions)):
            for j in range(i + 1, len(valid_versions)):

                policy_a, start_a, end_a = valid_versions[i]
                policy_b, start_b, end_b = valid_versions[j]

                if start_a <= end_b and start_b <= end_a:
                    errors.append(
                        f"OVERLAPPING_POLICY_EFFECTIVE_DATES: "
                        f"{policy_id} versions "
                        f"{policy_a.get('version')} and "
                        f"{policy_b.get('version')}"
                    )

    return errors
