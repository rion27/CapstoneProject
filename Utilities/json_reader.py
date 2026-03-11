import json
import os
from datetime import datetime


class JsonReader:

    @staticmethod
    def get_test_data():

        base_dir = os.path.dirname(os.path.dirname(__file__))

        file_path = os.path.join(base_dir, "TestData", "roundtrip_data.json")

        with open(file_path, "r") as f:
            data = json.load(f)

        # Convert DOB string to datetime
        for row in data:
            row["dob"] = datetime.strptime(row["dob"], "%Y-%m-%d")

        return data