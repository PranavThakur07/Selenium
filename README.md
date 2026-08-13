# Selenium Automation - Servicios

Test automation framework using Selenium WebDriver and Pytest for Servicios.

## Project Structure

```
.
├── .gitignore
├── README.md
└── Servicios_Automation
    ├── .env.example
    ├── conftest.py
    ├── requirements.txt
    ├── pages
    │   ├── bookings_page.py
    │   ├── dashboard_page.py
    │   └── login_page.py
    ├── screenshots
    ├── tests
    │   ├── test_bookings.py
    │   └── test_login.py
    └── utils
        └── logger.py
```

## Setup Instructions

1. **Clone repository**:
   ```bash
   git clone https://github.com/PranavThakur07/Selenium.git
   cd Selenium/Servicios_Automation
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   # Update .env with valid credentials
   ```

5. **Run tests**:
   ```bash
   pytest
   ```
