import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")
TEST_EMAIL = os.getenv("TEST_EMAIL", "rahul@test.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "Test@123")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
