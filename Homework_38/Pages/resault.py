from helper import Helper
from selenium.webdriver.common.by import By
import logging

class Result(Helper):

    results_links = (
        (By.XPATH, '//a[@data-testid="result-title-a"]'), "result_links")
    search_input = ((By.ID, 'search_form_input'), "search field")
    no_result_found = (
        (By.XPATH, "//span[contains(text(),'No results found for')]"),
        "result_links")

    def get_result_count(self):
        elements = self.find_elements(self.results_links)
        total = len(elements) if elements else 0
        logging.info(f"{total} links are found")
        return total

    def is_no_result_found_displayed(self):
        elem = self.find_element(self.no_result_found)
        displayed = elem is not None and elem.is_displayed()
        logging.info(f"'No results found' message displayed: {displayed}")
        return displayed

    def get_search_input_value(self):
        elem = self.find_element(self.search_input)
        value = elem.get_attribute('value') if elem else None
        logging.info(f"search field value is {value}")
        return value