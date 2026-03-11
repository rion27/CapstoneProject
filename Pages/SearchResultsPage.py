from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchResultsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    # LOCATORS

    filters_header = (By.CSS_SELECTOR, "h3.text-lg.font-bold.text-gray-900")

    book_now_buttons = (By.XPATH, "//button[.//span[text()='Book Now']]")

    loader = (By.ID, "page-loader")

    # METHODS

    def validate_search_results_page(self):

        # wait for loader to disappear
        self.wait.until(
            EC.invisibility_of_element_located(self.loader)
        )

        # wait until filters visible
        self.wait.until(
            EC.visibility_of_element_located(self.filters_header)
        )

    def click_first_flight(self):

        # wait until Book Now buttons appear
        book_buttons = self.wait.until(
            EC.visibility_of_all_elements_located(self.book_now_buttons)
        )

        first_flight = book_buttons[0]

        # scroll into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            first_flight
        )

        # click using JS (more stable)
        self.driver.execute_script(
            "arguments[0].click();",
            first_flight
        )