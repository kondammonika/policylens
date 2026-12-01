# PolicyLens AI

### Version-Aware Policy Validation and Regression Testing Framework

## 1. Project Overview

PolicyLens AI is a Python-based quality engineering framework designed to validate versioned business policies, evaluate refund eligibility, and identify policy-related regressions.

The project uses a customer refund policy scenario to demonstrate how changes in business rules can affect application behavior.

It combines YAML-based policy management, policy validation, business-rule evaluation, automated testing, regression report comparison, and Jenkins Continuous Integration.

## 2. Problem Statement

Business policies frequently change over time. When applications continue using outdated policy rules, they may produce incorrect business decisions.

Traditional functional testing may not adequately detect issues caused by policy version changes, effective dates, eligibility boundaries, or conflicting policy definitions.

PolicyLens AI addresses this challenge through version-aware policy validation and automated regression testing.

## 3. Project Objectives

- Load and validate versioned business policy definitions.
- Verify mandatory fields, data types, and policy configurations.
- Identify invalid policy versions and conflicting policy definitions.
- Evaluate refund eligibility using the active policy version.
- Validate business rules through automated test scenarios.
- Compare evaluation reports to identify changes between executions.
- Integrate automated testing into a Jenkins CI pipeline.

## 4. Technology Stack

| Technology            | Purpose |
|---                    |---|
| Python 3.14           | Core framework development |
| PyYAML                | Loading YAML policy definitions |
| pytest                | Automated test execution |
| Git                   | Source-code version control |
| GitHub                | Repository and source-code management |
| Jenkins               | Continuous Integration |
| JUnit XML             | Test result reporting |
| VS Code               | Development environment |

## 5. Project Architecture

PolicyLens AI follows a modular architecture that separates policy loading, policy validation, refund evaluation, report comparison, and automated testing.

### Main Components

| Component | Responsibility |
|---|---|
| Policy Loader | Reads policy definitions from YAML files. |
| Policy Validator | Validates policy structure, mandatory fields, data types, and version-related business rules. |
| Refund Evaluator | Determines refund eligibility based on applicable policy rules. |
| Report Comparator | Compares evaluation reports to identify differences between executions. |
| Test Suite | Validates policy loading, policy rules, refund decisions, and related scenarios. |
| Jenkins Pipeline | Automates checkout, environment setup, dependency installation, test execution, and report publishing. |

### Execution Flow

1. Policy definitions are maintained in YAML files.
2. The Policy Loader reads the policy definitions.
3. The Policy Validator checks policy structure and business constraints.
4. The Refund Evaluator determines refund eligibility.
5. pytest executes automated test scenarios.
6. The Report Comparator compares evaluation reports.
7. Jenkins executes the automated test suite and publishes test results.

## 6. Business Domain and Rules

### Initial Business Scenario

The project focuses on a customer refund policy where the refund eligibility window changes from 7 days to 14 days.

The framework validates whether the correct policy version and eligibility rules are applied.

### Key Business Rules

- Policies maintain version information.
- The active policy version determines refund evaluation.
- Each policy must have exactly one active version.
- Policy versions must follow valid version ordering.
- Invalid policy effective dates and overlapping policy periods are rejected according to the validation rules.
- Calendar days are used for eligibility calculations.
- The purchase date is considered day zero.
- The eligibility boundary is inclusive.
- A purchase exactly 14 calendar days before the evaluation date qualifies under a 14-day eligibility policy, provided the other policy conditions are satisfied.

## 7. Repository Structure


policylens-ai/
│
├── policies/
│   └── YAML policy definitions
│
├── src/
│   ├── policy_loader.py
│   ├── policy_validator.py
│   ├── refund_evaluator.py
│   ├── report_comparator.py
    ├── report_generator.py
│   ├── test_data_loader.py
│   └── run_refund.py
│
├── test_data/
│   └── Test input data
│
├── tests/
│   └── Automated test cases
│
├── .gitignore
├── JenkinsFile
├── PROJECT_REQUIREMENTS.md
├── README.md
└── requirements.txt

Generated reports are produced during execution and are not necessarily committed to the repository.

## 8. Testing Strategy

The framework uses pytest to validate policy configurations and refund evaluation behavior.

### Policy Loading Tests

- Verify successful loading of YAML policy files.
- Validate policy data loading behavior.
- Handle invalid or missing policy data.

### Policy Validation Tests

- Validate mandatory policy fields.
- Validate supported data types.
- Reject invalid date formats.
- Reject unsupported calculation types.
- Reject invalid refund flag values.
- Validate policy version ordering.
- Detect duplicate policy versions.
- Reject policies without an active version.
- Reject multiple active versions.
- Detect overlapping effective dates.

### Refund Evaluation Tests

- Verify refund eligibility using the active policy version.
- Validate eligibility window calculations.
- Verify inclusive eligibility boundaries.
- Test eligible and ineligible refund scenarios.
- Handle missing or invalid purchase dates.

### Regression and Reporting Tests

- Generate evaluation reports.
- Compare reports from different executions.
- Identify changes in evaluation results.

## 9. Installation and Setup

### Prerequisites

- Python 3.14
- Git
- Visual Studio Code

### Clone the Repository


git clone https://github.com/kondammonika/policylens-ai.git

cd policylens-ai


### Create a Virtual Environment

py -3.14 -m venv .venv


### Activate the Virtual Environment

For Windows Command Prompt:

.venv\Scripts\activate


For Windows PowerShell:

.\.venv\Scripts\Activate.ps1


### Install Dependencies


python -m pip install -r requirements.txt


## 10. Running the Framework

### Execute Automated Tests

python -m pytest -v

### Execute Refund Evaluation

python -m src.run_refund

The framework processes the configured policy definitions and test data and produces evaluation results.

## 11. Jenkins CI Integration

PolicyLens AI is integrated with Jenkins through a pipeline maintained in the repository as `JenkinsFile`.

### CI Pipeline Stages

| Stage | Description |
|---|---|
| Git Checkout | Retrieves the project source code from GitHub. |
| Python Verification | Verifies the configured Python installation. |
| Create Virtual Environment | Creates an isolated Python environment. |
| Install Dependencies | Installs packages from requirements.txt. |
| Execute PolicyLens Tests | Executes the automated pytest suite. |

### Test Reporting

The Jenkins pipeline also:

- Generates JUnit XML test results.
- Publishes test results in the Jenkins build.
- Archives generated reports as build artifacts.
- Displays build status based on pipeline execution.

The pipeline is configured to retrieve its definition from the GitHub repository and can be triggered manually using Jenkins Build Now.

## 12. Current Implementation Scope

The current implementation focuses on deterministic, version-aware policy validation, refund evaluation, automated testing, regression report comparison, and CI integration.

It provides a foundation for testing policy-driven AI applications.

A live LLM or RAG application and automated semantic evaluation of AI-generated responses are not currently part of the implemented framework.

## 13. Future Enhancements

Potential future enhancements include:

- Integration with a policy-driven LLM application.
- RAG-based response validation.
- LLM evaluation using DeepEval and Ragas.
- Semantic comparison of AI-generated answers against policy context.
- Impact-based test selection when policies change.
- API integration for end-to-end AI application testing.

## 14. Project Outcomes

PolicyLens AI demonstrates practical quality engineering capabilities through:

- Python-based automation framework development.
- YAML policy management and validation.
- Version-aware business-rule testing.
- Automated regression testing.
- Evaluation report comparison.
- GitHub source-code management.
- Jenkins CI pipeline integration.
- Automated test reporting.

## 15. Repository

**GitHub:** https://github.com/kondammonika/policylens-ai

**Project Name:** PolicyLens AI

**Category:** Quality Engineering / Test Automation

**Programming Language:** Python

**Automation Framework:** pytest

**CI Tool:** Jenkins