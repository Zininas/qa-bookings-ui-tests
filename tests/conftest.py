import pytest
from playwright.sync_api import Page, expect

from config import BASE_URL, USER
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def base_url():
    """pytest-playwright берёт отсюда адрес: page.goto("/") открывает приложение."""
    return BASE_URL

@pytest.fixture
def user_page(page:Page):
    login = LoginPage(page)
    login.open()

    login.login(USER["email"], USER["password"])
    expect(page.get_by_test_id("user-name")).to_be_visible()
    return page