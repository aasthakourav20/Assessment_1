"""JSON file processor."""

import json

from src.exceptions import FileProcessingError
from src.processors.base import FileProcessor


class JsonProcessor(FileProcessor):
    """Processes JSON array content and counts records."""

    def process(self, file_content: str) -> dict:
        try:
            data = json.loads(file_content)
        except json.JSONDecodeError as exc:
            raise FileProcessingError("Invalid JSON") from exc

        if not isinstance(data, list):
            raise FileProcessingError("JSON content must be an array of records")

        return {"record_count": len(data)}
