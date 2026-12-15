import allure
import pytest
from selenium import webdriver

from data import ADDRESSES, FAST_MODE
from pages.base_page import BasePage
from pages.route_page import RoutePage
from pages.taxi_page import TaxiPage


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--remote-debugging-pipe")
    browser = webdriver.Chrome(options=options)
    browser.set_window_size(1440, 1000)
    yield browser
    browser.quit()


@pytest.fixture
def route_page(driver):
    page = RoutePage(driver)
    page.open()
    return page


@pytest.fixture
def built_route(route_page):
    route_page.build_route(*ADDRESSES)
    return route_page


@pytest.fixture
def taxi_page(driver, built_route):
    built_route.select_mode(FAST_MODE)
    built_route.call_taxi()
    page = TaxiPage(driver)
    page.tariff_titles()
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when == "call" and browser is not None:
        allure.attach(BasePage(browser).screenshot(), "Экран после проверки", allure.attachment_type.PNG)
