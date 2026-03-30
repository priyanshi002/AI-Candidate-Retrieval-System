import pandas as pd


class ExcelReader:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def _clean_url(self, url: str) -> str:
        url = url.strip()

        if not url.startswith("http"):
            url = "https://" + url

        return url

    def read_data(self):
        df = pd.read_excel(self.file_path)

        required_cols = ["Full Name", "Linkedin ID"]

        for col in required_cols:
            if col not in df.columns:
                raise Exception(f"Column '{col}' not found in Excel")

        df = df[required_cols].dropna()

        records = df.to_dict(orient="records")

        # 🔥 clean URLs
        for record in records:
            record["Linkedin ID"] = self._clean_url(record["Linkedin ID"])

        return records