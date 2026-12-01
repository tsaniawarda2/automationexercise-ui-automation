# 🛍 AutomationExercise UI Automation
![Playwright](https://img.shields.io/badge/Playwright-UI_Testing-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pytest](https://img.shields.io/badge/Pytest-9.x-yellow)
![Allure](https://img.shields.io/badge/Allure-2.x-red)

UI Automation Testing project using **Python**, **Playwright**, and **Pytest**.

This project focuses on automating UI test scenarios for user authentication and account lifecycle flows—covering **Register**, **Login**, **Logout**, and **Delete Account**—using Page Object Model (POM) and structured test data.

## 🌐 Application Under Test (AUT)

🔗 **[AutomationExercise](https://www.automationexercise.com/)**

## 📌 Project Scope
Testing covers the following UI features:

### 📝 1. Register
- Register a new user account with valid details.
- Handle duplicate or existing email scenarios.

### 🔐 2. Login
- Login with valid email and password.
- Validate login failures with invalid credentials.

### 🚪 3. Logout
- Logout after successfully logging in and verify session termination.

### 🗑️ 4. Delete Account
- Delete an existing logged-in account and verify account removal confirmation.

## 🛠 Tech Stack
- 🎭 Playwright
- 🐍 Python
- 🧪 Pytest
- 📊 Allure
- 🔑 python-dotenv

## 🏗️ Project Structure
```text
automationexercise-ui-automation/
│
├── config/
├── constants/
├── data/
├── env/
├── fixtures/
├── pages/
├── tests/
│
├── node_modules/
│
├── .env
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
├── package.json
├── package-lock.json
└── README.md
```

## 🚀 Getting Started

### 1. Create Project
```bash
mkdir <your-project>
cd <your-project>
```

### 2. Create Virtual Environment
Create a virtual environment to isolate project dependencies.
```bash
python -m venv env
```

Activate the virtual environment:
```bash
env\Scripts\activate
```
If successful, `(env)` will appear in your terminal.

### 3. Setup Dependencies
Install all required Python dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt
```
Required packages (requirements.txt):
```text
pytest
playwright
pytest-playwright
requests
allure-pytest
python-dotenv
```

### 4. Install Playwright
Install Playwright:
```bash
playwright install
```

Or install Chromium only:
```bash
playwright install chromium
```

### 5. Configure Environment Variables
Create a `.env` file in the project root:
```env
BASE_URL=https://www.automationexercise.com
ENVIRONMENT=
HEADLESS=
SLOWMO=
```
The `.env` file is used to store project environment configurations.

### 6. Configure Pytest
The project uses `pytest.ini` to configure test execution.

Example configuration:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = -v
```

### 7. Install Allure Commandline
Allure requires two components:
- `allure-pytest`: Python plugin to generate test results in Allure format.
- `allure-commandline`: Tool to generate and display Allure reports.

Make sure Node.js and NPM are installed.
Verify the installation:
```bash
node --version
npm --version
```

Install Allure Commandline:
```bash
npm install --save-dev allure-commandline
```

Verify the installation:
```bash
npx allure-commandline --version
```

### 8. Run Automated Tests
Execute all test cases using Pytest:
```bash
pytest
```

To generate test results in Allure format:
```bash
pytest --alluredir=allure-results
```

### 9. Generate and Open Allure Report
Generate and open the Allure Report:
```bash
npx allure-commandline serve allure-results
```

The report provides an overview of:
- Total test cases.
- Passed test cases.
- Failed test cases.
- Broken test cases.
- Skipped test cases.
- Detailed test execution results.

## 📷 Allure Report
The following screenshot shows the test execution results generated using Allure Report.

### 📊 Report Overview
<img src="docs/img/Report 2026-12-01 183950 (1).png" width="900" alt="Allure Report Overview">

### 🧪 Test Suite Details
<img src="docs/img/Report 2026-12-01 183950 (2).png" width="900" alt="Allure Report Test Suite">

## 📝 Notes
- This project is created for learning and QA Automation portfolio purposes.
- UI test scenarios cover Register, Login, Logout, and Delete Account flows.
- Test scenarios include both positive and negative testing.
- Allure Report is used to visualize and analyze test execution results.

## 👩‍💻 Author
Tsania Warda