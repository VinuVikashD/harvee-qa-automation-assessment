import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com").rstrip("/")
STANDARD_USER = os.getenv("STANDARD_USER", "standard_user")
LOCKED_USER = os.getenv("LOCKED_USER", "locked_out_user")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "secret_sauce")
FIRST_NAME = os.getenv("FIRST_NAME", "Vinu")
LAST_NAME = os.getenv("LAST_NAME", "QA")
POSTAL_CODE = os.getenv("POSTAL_CODE", "600001")
HEADLESS = os.getenv("HEADLESS", "true").lower() not in {"0", "false", "no"}
