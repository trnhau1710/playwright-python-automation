# Playwright Python Automation Testing

## Overview

This project is designed to practice and develop Web Automation Testing
skills using Python, Playwright, and Pytest.

The main goal is to build a maintainable and reusable automation testing
framework, following software testing best practices.

## Technologies & Tools

- Python
- Playwright
- Pytest
- Visual Studio Code
- Git & GitHub
- GitHub Desktop

## Application Under Test

- Website: https://www.saucedemo.com/
- Application: SauceDemo
- Domain: E-commerce

## Testing Scope

- Login and Logout
- Product Listing
- Product Sorting
- Shopping Cart
- Checkout
- Order Confirmation
- End-to-End Testing
- Regression Testing

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd playwright-python-automation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install pytest-playwright
```

### 5. Install Playwright browsers

```bash
python -m playwright install
```

## Running Tests

Run all test cases:

```bash
python -m pytest
```

Run tests in headed mode:

```bash
python -m pytest --headed
```

Run tests with detailed results:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_login.py --headed -v
```

## Learning Roadmap

- [ ] Environment Setup
- [ ] Playwright Fundamentals
- [ ] Locators and Selectors
- [ ] Browser Actions
- [ ] Assertions and Auto-waiting
- [ ] Pytest Fixtures
- [ ] Data-Driven Testing
- [ ] Page Object Model (POM)
- [ ] Test Data Management
- [ ] Screenshots and Logging
- [ ] Test Reporting
- [ ] Cross-Browser Testing
- [ ] API Testing
- [ ] Parallel Test Execution
- [ ] CI/CD with GitHub Actions
- [ ] Automation Testing Framework

## Project Status

In Progress - Learning and Development.
