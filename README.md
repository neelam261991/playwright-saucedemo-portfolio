
# Playwright Python Automation Portfolio — SauceDemo

An end-to-end UI test automation framework built using **Python**, **Playwright**, and **Pytest** following the **Page Object Model (POM)** design pattern for the SauceDemo e-commerce application.

## 🚀 Tech Stack & Tools
* **Language:** Python 3
* **Automation Framework:** Playwright (Sync API)
* **Test Runner:** Pytest
* **Design Pattern:** Page Object Model (POM)
* **Reporting:** Pytest-HTML (`report.html`)

## 📂 Project Structure
```text
playwright-saucedemo-portfolio/
├── pages/
│   ├── login_page.py        # Login page locators & actions
│   ├── inventory_page.py    # Product sorting, selection & cart actions
│   └── checkout_page.py     # Checkout form & order confirmation actions
├── tests/
│   ├── test_login.py        # 6 Login positive, negative & validation tests
│   ├── test_cart.py         # 7 Add-to-cart, sorting, details & remove tests
│   └── test_checkout.py     # 3 End-to-end checkout & field validation tests
├── pytest.ini               # Pytest root path configuration
├── report.html              # Self-contained HTML test execution report
└── README.md                # Project documentation
```

## ✅ Test Coverage (16 Automated Scenarios)
1. **Authentication (`test_login.py` — 6 Tests):** Valid login, invalid credentials, locked-out user, empty username/password validation, and URL verification.
2. **Product & Cart Management (`test_cart.py` — 7 Tests):** Single & multiple item selection using index (`.nth()`), price sorting (Low to High), product details page addition, cart verification, and removal from inventory/cart pages.
3. **Checkout Flow (`test_checkout.py` — 3 Tests):** Complete end-to-end order placement (`Thank you for your order!`) and negative form validations (missing first name & postal code).

### Next Practice Goal
- Starting LetCode Workspace automation practice with Python & Pytest (POM).


## ▶️ How to Run the Tests
1. Install dependencies:
   ```bash
   pip install playwright pytest pytest-html
   playwright install
   ```
2. Run all tests and generate the HTML report:
   ```bash
   pytest --html=report.html --self-contained-html
   ```
