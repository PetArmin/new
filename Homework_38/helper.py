from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging


class Helper:
    def __init__(self, driver, wait_time=5):
        self.driver = driver
        self.wait_time = wait_time

    def open_new_page(self, url):
        try:
            self.driver.get(url)
            self.driver.maximize_window()
        except Exception:
            logging.error(f"Could not open {url}")

    def find_element(self, loc):
        """
        loc format: ((By.ID, "value"), "element name")
        """
        try:
            elem = WebDriverWait(self.driver, self.wait_time).until(
                EC.visibility_of_element_located(loc[0])
            )
            logging.info(f"{loc[1]} is found")
            return elem
        except Exception as e:
            logging.error(f"{loc[1]} is not found: {e}")

    def find_elements(self, loc):
        try:
            elements = WebDriverWait(self.driver, self.wait_time).until(
                EC.visibility_of_all_elements_located(loc[0])
            )
            return elements
        except Exception as e:
            logging.error(f"{loc[1]} are not found: {e}")

    def find_element_and_click(self, loc):
        try:
            elem = WebDriverWait(self.driver, self.wait_time).until(
                EC.element_to_be_clickable(loc[0])
            )
            elem.click()
        except Exception as e:
            logging.error(f"{loc[1]} is not clickable: {e}")

    def find_element_send_keys(self, loc, text):
        try:
            elem = WebDriverWait(self.driver, self.wait_time).until(
                EC.visibility_of_element_located(loc[0])
            )
            elem.send_keys(text)
        except Exception as e:
            logging.error(f"{loc[1]} is not found: {e}")

    def driver_close(self):
        try:
            self.driver.close()
        except Exception as e:
            logging.error(f"Could not close driver: {e}")