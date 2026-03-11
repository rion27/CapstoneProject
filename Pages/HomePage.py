import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

# LOCATORS

    departure_city = (By.XPATH, "//input[@placeholder='Departure City or Airport']")
    arrival_city = (By.XPATH, "//input[@id='arrival_airport_input']")
    departure_date = (By.XPATH, "//input[@placeholder='Departure Date']")
    search_button = (By.XPATH, "(//button[@type='submit'])[1]")

    departure_suggestion = (By.XPATH, "//span[normalize-space()='Chhatrapati Shivaji Intl']")
    arrival_suggestion = (By.XPATH, "//span[normalize-space()='Borjhar']")

    calendar_date = (By.XPATH, "//body/div[3]/div/table/tbody/tr[5]/td[6]/div")

    trip_dropdown = (By.XPATH, "//span[@x-text='getSelectedName()']")
    round_trip_option = (By.XPATH, "//span[normalize-space()='Round Trip']")

    departure_dates = (
        By.XPATH,
        "(//div[contains(@class,'datepicker-days')])[1]//div[not(contains(@class,'disabled'))]"
    )

    return_dates = (
        By.XPATH,
        "(//div[contains(@class,'datepicker-days')])[2]//div[not(contains(@class,'disabled'))]"
    )

# METHODS

    def open_home_page(self):

        self.driver.get("https://phptravels.net/flights")
        time.sleep(5)

    def validate_home_page(self):

        assert "flights" in self.driver.current_url

    def select_departure_city(self, city):

        departure_field = self.wait.until(
            EC.element_to_be_clickable(self.departure_city)
        )

        departure_field.clear()
        departure_field.send_keys(city)

        time.sleep(2)

        suggestion = self.wait.until(
            EC.element_to_be_clickable(self.departure_suggestion)
        )

        suggestion.click()

        time.sleep(2)

    def select_arrival_city(self, city):

        arrival_field = self.wait.until(
            EC.element_to_be_clickable(self.arrival_city)
        )

        arrival_field.clear()
        arrival_field.send_keys(city)

        time.sleep(2)

        suggestion = self.wait.until(
            EC.element_to_be_clickable(self.arrival_suggestion)
        )

        suggestion.click()

        time.sleep(2)

    def select_departure_date(self):

        date_field = self.wait.until(
            EC.element_to_be_clickable(self.departure_date)
        )

        self.driver.execute_script("arguments[0].click();", date_field)

        time.sleep(2)

        target_date = self.wait.until(
            EC.element_to_be_clickable(self.calendar_date)
        )

        self.driver.execute_script("arguments[0].click();", target_date)

        time.sleep(2)

    def click_search_flights(self):

        time.sleep(2)

        search_btn = self.wait.until(
            EC.presence_of_element_located(self.search_button)
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", search_btn)

        time.sleep(1)

        self.driver.execute_script("arguments[0].click();", search_btn)

    def select_round_trip_and_dates(self):

        trip_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.trip_dropdown)
        )
        trip_dropdown.click()

        round_trip_option = self.wait.until(
            EC.element_to_be_clickable(self.round_trip_option)
        )
        round_trip_option.click()

        time.sleep(2)

        departure_picker = self.wait.until(
            EC.element_to_be_clickable(self.departure_date)
        )

        departure_picker.click()

        departure_dates = self.wait.until(
            EC.presence_of_all_elements_located(self.departure_dates)
        )

        departure_dates[8].click()

        time.sleep(2)

        return_dates = self.wait.until(
            EC.presence_of_all_elements_located(self.return_dates)
        )

        return_dates[10].click()

        time.sleep(2)