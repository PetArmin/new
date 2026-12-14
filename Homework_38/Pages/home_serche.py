import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from helper import Helper

class Search(Helper):

    inp_search_page = ((By.XPATH, "//div[@data-mode='search']/textarea"), 
                       "search_field")

    def search_text(self, text):
        try:
            self.find_element_send_keys(self.inp_search_page, text)
            self.find_element(self.inp_search_page).send_keys(Keys.ENTER)
        except Exception as e:
            logging.error(f"Error during search: {e}")
            self.driver.save_screenshot("search_error.png")