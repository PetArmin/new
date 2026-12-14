# DuckDuckGo Search Automation (PyTest + Selenium)
url - https://duckduckgo.com/
Automated UI tests for DuckDuckGo search functionality built with Python, Selenium WebDriver, PyTest, and the Page Object Model (POM) design pattern.

## Project Structure

```text
Homework_38/
Pages/
  home_serche.py      # Search page locators and actions
resault.py            # Search results page locators and actions
Test_Data/
data.py               # Test input data
Tests/
  test_positive.py    # Positive search test case
test_negative.py      # Negative search test case
config.py             # Base URL configuration
conftest.py           # PyTest fixtures (WebDriver, pages, logging)
helper.py             # Base Helper class with Selenium wrappers
 README.md            # Project documentation
```

## Prerequisites

* Python 3.x
* Google Chrome browser
* Installed packages: `selenium`, `pytest`

## Setup & Installation

1. Navigate to the project directory:
   ```bash
   cd Homework_38
   ```

2. Install dependencies:
   ```bash
   python -m pip install selenium pytest
   ```

## Running Tests

Run all tests with verbose output:
```bash
python -m pytest -v
```

Run a specific test file:
```bash
python -m pytest Tests/test_positive.py -v
```

## Logs

Execution logs are automatically saved to `app_new.log` in the root directory after each test run.
