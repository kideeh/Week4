# Task 2: Automated Testing with AI

## Objective
Automate a login page test case using Python Selenium. Test both valid and invalid credentials and demonstrate how AI improves testing reliability.

---

## Test Scenario

### Steps:
1. Open the login page.
2. Enter valid credentials → expect a success message.
3. Enter invalid credentials → expect an error message.

---

## Python Selenium Script
- See `login_test.py` for full implementation.

Example commands used:
```python
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
AI-Powered Testing Benefits

AI-assisted testing tools like Selenium IDE or AI plugins improve test automation by:

Automatically identifying UI elements even if IDs or layout change.

Suggesting missing test scenarios such as empty fields or edge cases.

Reducing manual maintenance when the UI is updated.

This ensures faster test creation, higher coverage, and fewer errors. Running this script confirms both valid and invalid login scenarios, demonstrating reliability and efficiency of AI-assisted testing.
Deliverables

Python script: login_test.py

Screenshot of test results showing pass/fail

README.md (this file)