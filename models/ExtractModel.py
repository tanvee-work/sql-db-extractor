from config.db import db_conn
import json
import pandas as pd

class ExtractModel:

    @staticmethod
    def process_file(file):
        name = file.filename.lower()

        if name.endswith(".json"):
            return ExtractModel._from_json(file)

        if name.endswith(".xlsx"):
            return ExtractModel._from_xlsx(file)

        return "Unsupported file type"

    @staticmethod
    def _from_json(file):
        data = json.load(file)
        conn = db_conn()
        cursor = conn.cursor()

        count = 0
        if isinstance(data, list):
            for row in data:
                cursor.execute(
                    "INSERT INTO extracted_structured_data (source_name, row_data) VALUES (%s,%s)",
                    (file.filename, json.dumps(row))
                )
                count += 1
        else:
            cursor.execute(
                "INSERT INTO extracted_structured_data (source_name, row_data) VALUES (%s,%s)",
                (file.filename, json.dumps(data))
            )
            count = 1

        conn.commit()
        cursor.close()
        conn.close()
        return f"{count} JSON rows stored"

    @staticmethod
    def _from_xlsx(file):
        df = pd.read_excel(file)

        conn = db_conn()
        cursor = conn.cursor()

        for _, row in df.iterrows():
            cursor.execute(
                "INSERT INTO extracted_structured_data (source_name, row_data) VALUES (%s,%s)",
                (file.filename, row.to_json())
            )

        conn.commit()
        cursor.close()
        conn.close()
        return f"{len(df)} Excel rows stored"