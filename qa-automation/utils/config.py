import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")
UI_BASE_URL = os.getenv("UI_BASE_URL", "http://127.0.0.1:5173")

ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@shopsphere.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "Admin@12345")

CUSTOMER_EMAIL = os.getenv("CUSTOMER_EMAIL", "alice@shopsphere.com")
CUSTOMER_PASSWORD = os.getenv("CUSTOMER_PASSWORD", "Customer@123")

SECOND_CUSTOMER_EMAIL = os.getenv("SECOND_CUSTOMER_EMAIL", "bob@shopsphere.com")
SECOND_CUSTOMER_PASSWORD = os.getenv("SECOND_CUSTOMER_PASSWORD", "Customer@123")
