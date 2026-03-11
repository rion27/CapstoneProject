import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ConfirmationPage:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

# LOCATORS

    success_message = (
        By.XPATH,
        "//h4[normalize-space()='Invoice Information']"
    )

    download_invoice_button = (
        By.XPATH,
        "//span[normalize-space()='download']"
    )

# METHODS

    def validate_booking_success(self):

        success = self.wait.until(
            EC.visibility_of_element_located(self.success_message)
        )

        assert success.is_displayed()

        time.sleep(3)

    def validate_passenger_details(self, first_name, last_name):

        page_source = self.driver.page_source

        assert first_name in page_source
        assert last_name in page_source

        time.sleep(2)

    def download_invoice(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.download_invoice_button)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            button
        )

        time.sleep(2)

        button.click()

        time.sleep(5)

    def verify_invoice_download(self):

        download_folder = r"C:/Users/rionb/Downloads"

        files = os.listdir(download_folder)

        pdf_files = [file for file in files if file.endswith(".pdf")]

        assert len(pdf_files) > 0