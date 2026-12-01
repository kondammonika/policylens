# Policy Schema


# Policy Schema

## 1. Required Policy Fields
- policy_id
- policy_name
- version
- status
- effective_from
- effective_until
- eligibility_window_days
- refund_allowed
- calculation

## 2. Data Types
 - policy_id      -- string
- policy_name     --string
- version         --int
- status          --string
- effective_from  --date
- effective_until  --date/null
- eligibility_window_days  --int
- refund_allowed   --boolean
- calculation      --string

## 3. Validation Rules
1. policy id and name are mandatory fileds and if they dont exist reject policy
2. policy active /new version should be greator than previous versions
3. Invalid date format - reject policy
4. if Retfund_allowed is "true" as string - reject policy becuase it should be boolean
5. calculation is unsupported reject policy
6. purchase date is null reject policy
7. If purchase date is greator than effective_from reject policy
8. if eligibility window is other than int reject policy
9. if status is other than active check for active and if doesnt exist reject policy
10.eligibility window is zero or negative - reject policy

## 4. Cross-Version Validation
Version numbers must be unique for each policy ID.

eligibility_window_days must be a positive integer

A new version must have a higher version number than the previous version.

The previous version's end date must be earlier than the next version's start date.

Version effective periods must not overlap.

Exactly one version must have active status.

The active version must have a null end date.

## 5. Business Rules
- Current active version determines policy selection.
- Day 14 is eligible under v2.
- Calendar days are counted.
- Purchase date is day zero.

1. The policy version marked as active is used for refund evaluation.
2. Exactly one active version must exist for a policy.
3. The eligibility window is inclusive.
4. Calendar days are used for eligibility calculations.
5. The purchase date is treated as day zero.
6. A refund request is eligible when elapsed days are less than or equal to the policy's eligibility 