import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from playwright.sync_api import Page

from config.settings import BASE_URL, HEADLESS
from pages.authentication.login_page import LoginPage

ROOT = Path(__file__).resolve().parents[1]


def _wait_for_server(host: str, port: int, process: subprocess.Popen, timeout: float = 15):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Demo application stopped before becoming ready.")
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.2)
    raise TimeoutError("Demo application did not start in time.")


@pytest.fixture(scope="session", autouse=True)
def demo_server():
    """Start the sample application once for the test session."""
    host = "127.0.0.1"
    port = int(BASE_URL.rsplit(":", 1)[1])
    env = os.environ.copy()
    process = subprocess.Popen(
        [sys.executable, str(ROOT / "demo_app" / "app.py")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        _wait_for_server(host, port, process)
        yield
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


@pytest.fixture
def browser_context_args(browser_context_args):
    return {**browser_context_args, "ignore_https_errors": True}


@pytest.fixture
def login_page(page: Page):
    login = LoginPage(page)
    login.open(BASE_URL)
    return login
