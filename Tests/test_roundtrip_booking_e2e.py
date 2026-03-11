import pytest

from Pages.HomePage import HomePage
from Pages.SearchResultsPage import SearchResultsPage
from Pages.BookingPage import BookingPage
from Pages.ConfirmationPage import ConfirmationPage

from Utilities.json_reader import JsonReader
from Utilities.Logger import LogGen


class TestRoundTripBooking:

    logger = LogGen.loggen()

    test_data = JsonReader.get_test_data()

    @pytest.mark.regression
    @pytest.mark.roundtrip
    @pytest.mark.parametrize("data", test_data)
    def test_round_trip_booking(self, driver, data):
        self.logger.info("Starting round trip booking E2E test")

        home = HomePage(driver)
        results = SearchResultsPage(driver)
        booking = BookingPage(driver)
        confirmation = ConfirmationPage(driver)

        self.logger.info("Opening flights homepage")
        home.open_home_page()

        self.logger.info("Validating homepage loaded")
        home.validate_home_page()

        self.logger.info("Selecting round trip and dates")
        home.select_round_trip_and_dates()

        self.logger.info("Selecting departure city: Mumbai")
        home.select_departure_city("Mumbai")

        self.logger.info("Selecting arrival city: Guwahati")
        home.select_arrival_city("Guwahati")

        self.logger.info("Clicking search flights")
        home.click_search_flights()

        self.logger.info("Validating search results page")
        results.validate_search_results_page()

        self.logger.info("Selecting first available flight")
        results.click_first_flight()

        self.logger.info("Validating booking page")
        booking.validate_booking_page()

        self.logger.info("Selecting title: Mr")
        booking.select_title()

        self.logger.info(f"Entering first name: {data['first_name']}")
        booking.enter_first_name(data["first_name"])

        self.logger.info(f"Entering last name: {data['last_name']}")
        booking.enter_last_name(data["last_name"])

        self.logger.info(f"Entering email: {data['email']}")
        booking.enter_email(data["email"])

        self.logger.info("Selecting country code: +91")
        booking.select_country_code()

        self.logger.info(f"Entering phone number: {data['phone']}")
        booking.enter_phone(data["phone"])

        self.logger.info("Scrolling to passenger details section")
        booking.scroll_to_passenger_section()

        self.logger.info("Selecting nationality: India")
        booking.select_nationality()

        self.logger.info(f"Selecting DOB: {data['dob']}")
        booking.select_dob(data["dob"])

        self.logger.info(f"Entering passport number: {data['passport_number']}")
        booking.enter_passport_number(data["passport_number"])

        self.logger.info("Selecting payment method: Credit Card")
        booking.select_credit_card()

        self.logger.info("Accepting Terms and Conditions")
        booking.accept_terms()

        self.logger.info("Clicking confirm booking")
        booking.confirm_booking()

        self.logger.info("Validating booking success page")
        confirmation.validate_booking_success()

        self.logger.info(
            f"Validating passenger details: {data['first_name']} {data['last_name']}"
        )
        confirmation.validate_passenger_details(
            data["first_name"],
            data["last_name"]
        )

        self.logger.info("Downloading invoice")
        confirmation.download_invoice()

        self.logger.info("Verifying invoice download")
        confirmation.verify_invoice_download()

        self.logger.info("Invoice validated successfully")