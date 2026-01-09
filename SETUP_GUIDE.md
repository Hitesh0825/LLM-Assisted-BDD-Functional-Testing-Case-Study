# Setup and Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Internet connection (for LLM API, optional)

## Step-by-Step Setup

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd NTTDATA

# Or extract the project files to a directory
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install
```

This will install Chromium, Firefox, and WebKit browsers needed for testing.

### 5. Configure Environment Variables (Optional)

Create a `.env` file in the project root:

```bash
# .env file
OPENAI_API_KEY=your_openai_api_key_here
APP_URL=http://localhost:8000
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.3
```

**Note**: If you don't provide an OpenAI API key, the system will use mock scenarios (works without API).

### 6. Start the Sample Web Application

Open a terminal and run:

```bash
# Navigate to project directory
cd NTTDATA

# Start the web server
python -m http.server 8000 --directory app
```

Keep this terminal open. The application will be available at `http://localhost:8000`

### 7. Run the BDD Testing Orchestrator

Open a new terminal and run:

```bash
# Activate virtual environment if not already active
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Run the orchestrator
python run_tests.py
```

Or directly:

```bash
python src/orchestrator.py
```

## Usage Instructions

### Interactive Mode

1. When prompted, choose to use custom requirements or sample requirements
2. If using custom, enter your business requirements
3. Review the generated scenarios
4. Review the validation report
5. Approve or deny the test execution
6. View the execution results

### Sample Requirements

The system includes sample requirements:
```
The user management system should allow users to:
1. Login with valid credentials
2. Register new users with unique usernames
3. Approve pending requests by request ID
4. Handle invalid login attempts gracefully
5. Prevent duplicate username registration
```

## Verifying Installation

### Check Python Version
```bash
python --version
# Should be 3.8 or higher
```

### Check Installed Packages
```bash
pip list
# Should show: openai, playwright, playwright-bdd, etc.
```

### Test Web Application
1. Open browser
2. Navigate to `http://localhost:8000`
3. Try logging in with:
   - Username: `admin`
   - Password: `admin123`

### Test Orchestrator
```bash
python run_tests.py
# Should run without errors
```

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Make sure virtual environment is activated and dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Playwright browsers not found
**Solution**: Install Playwright browsers
```bash
playwright install
```

### Issue: Port 8000 already in use
**Solution**: Use a different port
```bash
python -m http.server 8080 --directory app
```
Then update `APP_URL` in `.env` or step definitions

### Issue: OpenAI API errors
**Solution**: The system works in mock mode without API key. Check your API key if provided.

### Issue: Tests fail to execute
**Solution**: 
1. Ensure web application is running on port 8000
2. Check that Playwright browsers are installed
3. Verify step definitions are generated correctly

## Project Structure

```
NTTDATA/
├── app/                    # Web application
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── src/                    # Source code
│   ├── llm_generator.py
│   ├── validator.py
│   ├── approval.py
│   ├── executor.py
│   └── orchestrator.py
├── features/              # Generated features (created at runtime)
├── steps/                 # Step definitions (created at runtime)
├── reports/               # Reports (created at runtime)
├── requirements.txt
├── README.md
├── CASE_STUDY_DOCUMENTATION.md
├── CASE_STUDY_PRESENTATION.md
└── run_tests.py
```

## Next Steps

1. Review the generated scenarios in `reports/generated_scenarios.feature`
2. Check validation reports in `reports/validation_report.txt`
3. Review execution results in `reports/execution_summary.txt`
4. Check approval history in `reports/approvals.json`

## Support

For issues or questions:
1. Check the README.md file
2. Review CASE_STUDY_DOCUMENTATION.md
3. Check the code comments in source files

