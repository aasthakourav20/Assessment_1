"""CSV file processor."""

import csv
from io import StringIO

from src.exceptions import FileProcessingError
from src.processors.base import FileProcessor


class CsvProcessor(FileProcessor):
    """Processes CSV content and counts data rows."""

    def process(self, file_content: str) -> dict:
        reader = csv.reader(StringIO(file_content))
        rows = list(reader)

        if not rows:
            raise FileProcessingError("CSV must contain a header row")

        return {"record_count": max(len(rows) - 1, 0)}
