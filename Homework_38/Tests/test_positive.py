import logging
import allure
from Test_Data import data

@allure.title("Verify positive search returns results")
def test_verify_result_exists(pages):
    logging.info("test_verify_existing_search IS STARTED")
    try:
        with allure.step(f"Search for existing word: {data.existing_search_word}"):
            pages["search"].search_text(data.existing_search_word)
        
        with allure.step("Verify result count is greater than 0"):
            total = pages["result"].get_result_count()
            assert total > 0, "FAIL: no results found, expected at least 1"
            
        logging.info("PASS: test_verify_existing_search")
        
    except Exception as e:
        logging.error(f"ERROR in test_verify_result_exists: {e}")
        pages["helper"].take_screenshot("positive_search_error")
        raise
