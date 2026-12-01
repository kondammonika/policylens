from datetime import date


def parse_date(value):
	"""Convert a date string into a Python date object."""

	if isinstance(value, date):
		return value

	if not isinstance(value, str):
		raise ValueError("Date must be provided as YYYY-MM-DD")

	try:
		return date.fromisoformat(value)
	except ValueError:
		raise ValueError(f"Invalid date format: {value}")


def select_active_policy(policies, policy_id):
	"""Select exactly one active version of the requested policy."""

	matching_policies = [
		policy for policy in policies
		if policy.get("policy_id") == policy_id
		and policy.get("status") == "active"
	]

	if len(matching_policies) == 0:
		raise ValueError("NO_ACTIVE_POLICY")

	if len(matching_policies) > 1:
		raise ValueError("MULTIPLE_ACTIVE_POLICIES")

	return matching_policies[0]


def calculate_elapsed_days(purchase_date, refund_request_date):
	"""Calculate calendar days between purchase and refund request."""

	purchase = parse_date(purchase_date)
	request = parse_date(refund_request_date)

	if purchase > request:
		raise ValueError("PURCHASE_DATE_AFTER_REQUEST_DATE")

	return (request - purchase).days


def evaluate_refund(policies, policy_id,
					purchase_date, refund_request_date):
	"""Evaluate whether a customer is eligible for a refund."""

	try:
		# 1. Select active policy
		policy = select_active_policy(policies, policy_id)

		# 2. Validate dates
		purchase = parse_date(purchase_date)
		request = parse_date(refund_request_date)

		if purchase > request:
			raise ValueError("PURCHASE_DATE_AFTER_REQUEST_DATE")

		# 3. Validate policy effective dates
		effective_from = parse_date(policy["effective_from"])

		effective_until = policy.get("effective_until")

		if purchase < effective_from:
			raise ValueError("PURCHASE_BEFORE_POLICY_EFFECTIVE_DATE")

		if effective_until is not None:
			effective_until = parse_date(effective_until)

			if effective_from > effective_until:
				raise ValueError("INVALID_POLICY_EFFECTIVE_PERIOD")

			if purchase > effective_until:
				raise ValueError("PURCHASE_AFTER_POLICY_EFFECTIVE_DATE")

		# 4. Calculate elapsed days
		elapsed_days = (request - purchase).days

		# 5. Check refund permission
		if policy.get("refund_allowed") is not True:
			raise ValueError("REFUND_NOT_ALLOWED")

		# 6. Check eligibility window
		eligibility_window = policy.get("eligibility_window_days")

		if type(eligibility_window) is not int or eligibility_window < 0:
			raise ValueError("INVALID_ELIGIBILITY_WINDOW")

		if elapsed_days > eligibility_window:
			raise ValueError("ELIGIBILITY_WINDOW_EXCEEDED")

		# 7. Return approval
		return {
			"decision": "APPROVED",
			"policy_id": policy_id,
			"policy_version": policy["version"],
			"days_elapsed": elapsed_days,
			"eligibility_window_days": eligibility_window,
			"reason": "Refund request is within the eligibility window"
		}

	except (ValueError, KeyError, TypeError) as error:

		return {
			"decision": "REJECTED",
			"policy_id": policy_id,
			"reason": str(error)
		}
