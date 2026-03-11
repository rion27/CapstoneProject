import time
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BookingPage:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

#LOCATORS

    booking_header = (By.XPATH, "//h1[normalize-space()='Booking']")

    title_dropdown = (By.XPATH, "//select[@x-model='primary_guest.title']")
    mr_option = (By.XPATH, "(//option[@value='Mr'])[1]")

    first_name_input = (By.XPATH, "//input[@placeholder='Enter First Name']")
    last_name_input = (By.XPATH, "//input[@placeholder='Enter Last Name']")

    email_input = (By.XPATH, "//input[@x-model='primary_guest.email']")
    phone_input = (By.XPATH, "//input[@placeholder='Enter Phone Number']")

    country_code_dropdown = (By.XPATH, "//select[@x-model='primary_guest.country_code']")
    india_code_option = (By.XPATH, "//option[normalize-space()='IN +91']")

    passenger_section = (By.XPATH, "//h3[normalize-space()='Passengers Details']")

    nationality_dropdown = (By.XPATH, "(//select[@class='select'])[4]")
    nationality_india = (By.XPATH, "//option[normalize-space()='India']")

    dob_day_dropdown = (By.CSS_SELECTOR, "select[x-model='formData.passengers.adult_0.dob_day']")
    dob_month_dropdown = (By.CSS_SELECTOR, "select[x-model='formData.passengers.adult_0.dob_month']")
    dob_year_dropdown = (By.CSS_SELECTOR, "select[x-model='formData.passengers.adult_0.dob_year']")

    dob_day_option = "//option[@value='{}']"
    dob_month_option = "//option[contains(text(),'{}')]"
    dob_year_option = "//option[@value='{}']"

    passport_input = (By.XPATH, "//input[@placeholder='6 - 15 Numbers']")

    credit_card_option = (By.XPATH, "//div[normalize-space()='Credit Card']")

    terms_checkbox = (
        By.XPATH,
        "//div[@class='checkbox-item']//span[contains(@class,'checkbox-icon')]"
    )

    confirm_booking_button = (By.XPATH, "//span[normalize-space()='lock']")

# PAGE VALIDATION

    def validate_booking_page(self):

        header = self.wait.until(
            EC.visibility_of_element_located(self.booking_header)
        )

        assert header.is_displayed()
        time.sleep(2)

# GUEST DETAILS

    def select_title(self):

        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.title_dropdown)
        )
        dropdown.click()

        mr = self.wait.until(
            EC.element_to_be_clickable(self.mr_option)
        )
        mr.click()

        time.sleep(2)

    def enter_first_name(self, first_name):

        field = self.wait.until(
            EC.visibility_of_element_located(self.first_name_input)
        )

        field.clear()
        field.send_keys(first_name)
        time.sleep(1)

    def enter_last_name(self, last_name):

        field = self.wait.until(
            EC.visibility_of_element_located(self.last_name_input)
        )

        field.clear()
        field.send_keys(last_name)
        time.sleep(1)

    def enter_email(self, email):

        field = self.wait.until(
            EC.visibility_of_element_located(self.email_input)
        )

        field.clear()
        field.send_keys(email)
        time.sleep(1)

    def select_country_code(self):

        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.country_code_dropdown)
        )

        dropdown.click()

        option = self.wait.until(
            EC.element_to_be_clickable(self.india_code_option)
        )

        option.click()
        time.sleep(1)

    def enter_phone(self, phone):

        field = self.wait.until(
            EC.visibility_of_element_located(self.phone_input)
        )

        field.clear()
        field.send_keys(phone)
        time.sleep(1)

# PASSENGER DETAILS

    def scroll_to_passenger_section(self):

        section = self.wait.until(
            EC.visibility_of_element_located(self.passenger_section)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            section
        )

        time.sleep(2)

    def select_nationality(self):

        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.nationality_dropdown)
        )

        dropdown.click()

        option = self.wait.until(
            EC.element_to_be_clickable(self.nationality_india)
        )

        option.click()
        time.sleep(2)

# DOB

    def select_dob(self, dob):
        day = f"{dob.day:02d}"
        month = dob.strftime("%m")
        year = dob.year

        day_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.dob_day_dropdown)
        )
        day_dropdown.click()

        day_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.dob_day_option.format(day))
            )
        )
        day_option.click()

        month_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.dob_month_dropdown)
        )
        month_dropdown.click()

        month_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.dob_month_option.format(month))
            )
        )
        month_option.click()

        year_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.dob_year_dropdown)
        )
        year_dropdown.click()

        year_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.dob_year_option.format(year))
            )
        )
        year_option.click()

# PASSPORT

    def enter_passport_number(self, passport):

        field = self.wait.until(
            EC.visibility_of_element_located(self.passport_input)
        )

        field.clear()
        field.send_keys(passport)

# PAYMENT

    def select_credit_card(self):

        option = self.wait.until(
            EC.element_to_be_clickable(self.credit_card_option)
        )

        self.driver.execute_script("arguments[0].click();", option)
        time.sleep(2)

    def accept_terms(self):

        checkbox = self.wait.until(
            EC.presence_of_element_located(self.terms_checkbox)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            checkbox
        )

        time.sleep(1)

        self.driver.execute_script(
            "arguments[0].click();",
            checkbox
        )

        time.sleep(2)

    def confirm_booking(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.confirm_booking_button)
        )

        self.driver.execute_script("arguments[0].click();", button)

        time.sleep(5)