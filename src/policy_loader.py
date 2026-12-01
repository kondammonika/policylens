
from pathlib import Path
import yaml


def load_policy_file(policy_data_file):

    policy_data_file = Path(policy_data_file)

    policy_files = policy_data_file.glob("*.yaml")

    all_policies = []

    for policy_file in policy_files:

        with open(policy_file, 'r') as file:

            policy_data = yaml.safe_load(file)

            all_policies.append(policy_data)

    return all_policies
