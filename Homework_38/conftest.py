import logging
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import config
from helper import Helper
from Pages.home_serche import Search
from Pages.resault import Result

@pytest.fixture(scope="session", autouse=True)
def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename="app_new.log",
        filemode="w",
        force=True
    )

@pytest.fixture(scope="function")
def driver(request):
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

    driver_instance = webdriver.Chrome(options=chrome_options)
    yield driver_instance

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        allure.attach(
            driver_instance.get_screenshot_as_png(),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG
        )
    driver_instance.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

@pytest.fixture
def pages(driver):
    helper_obj = Helper(driver)
    helper_obj.open_new_page(config.url)
    return {
        "helper": helper_obj,
        "search": Search(driver),
        "result": Result(driver)
    }
