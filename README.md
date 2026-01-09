# LLM-Assisted BDD Functional Testing Module

## Overview
This project implements an LLM-assisted Functional Testing module that generates BDD-style test scenarios from plain-English business requirements and automatically executes them against a sample web application.

## Features
- **LLM-Powered Scenario Generation**: Converts plain-English requirements into Gherkin scenarios (Given-When-Then)
- **Positive & Negative Flows**: Generates both happy path and negative test scenarios
- **Automatic Selection**: Automatically identifies and selects "happy path" scenarios for automation
- **Validation**: Validates scenarios against known actions (login, submit, approve, etc.)
- **Manual Approval**: Requires manual approval before executing automated tests
- **BDD Framework**: Uses Playwright-BDD for test execution

## Project Structure
```
.
├── app/                    # Sample web application
├── src/                    # Source code
│   ├── llm_generator.py   # LLM integration for scenario generation
│   ├── validator.py       # Scenario validation module
│   ├── approval.py        # Manual approval mechanism
│   ├── executor.py        # Test execution module
│   └── orchestrator.py    # Main orchestrator
├── features/              # Generated Gherkin features
├── reports/               # Test reports and validation results
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Add your OpenAI API key to .env
   ```

3. **Run the Application**
   ```bash
   python -m http.server 8000 --directory app
   ```

4. **Generate and Execute Tests**
   ```bash
   python src/orchestrator.py
   ```

## Usage

1. Provide plain-English business requirements
2. LLM generates Gherkin scenarios (positive and negative)
3. System validates scenarios and filters happy path scenarios
4. Manual approval is requested
5. Approved scenarios are executed automatically
6. Reports are generated

## Output
- Generated Gherkin scenarios (`.feature` files)
- Validation reports
- Test execution results
- Manual approval records

