import logging
import allure
from Test_Data import data

@allure.title("Verify negative search returns no results")
def test_verify_result_not_exists(pages):
    logging.info("test_verify_non_existing_search IS STARTED")
    try:
        with allure.step(f"Search for non-existing word: {data.search_word}"):
            pages["search"].search_text(data.search_word)
        
        with allure.step("Verify result count is 0 and message is displayed"):
            total = pages["result"].get_result_count()
            assert total == 0, f"FAIL: {total} results found, expected 0"
            assert pages["result"].is_no_result_found_displayed(), "No Result Found Message is not displayed"
            
        pages["helper"].take_screenshot("negative_search_result")
        logging.info("PASS: test_verify_non_existing_search")
        
    except Exception as e:
        logging.error(f"ERROR in test_verify_result_not_exists: {e}")
        pages["helper"].take_screenshot("negative_search_error")
        raise
