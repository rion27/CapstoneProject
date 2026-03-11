from openpyxl import load_workbook
import os


class ExcelUtils:

    def __init__(self):

        base_dir = os.path.dirname(os.path.dirname(__file__))

        file_path = os.path.join(base_dir, "TestData", "test_data.xlsx")

        self.workbook = load_workbook(file_path)

        self.sheet = self.workbook.active

    def get_test_data(self):

        data = []

        for row in self.sheet.iter_rows(min_row=2, values_only=True):

            data.append({
                "first_name": row[0],
                "last_name": row[1],
                "email": row[2],
                "phone": row[3],
                "dob": row[4],
                "passport_number": row[5]
            })

        return data