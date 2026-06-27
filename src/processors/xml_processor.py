"""XML file processor."""

import xml.etree.ElementTree as ET

from src.exceptions import FileProcessingError
from src.processors.base import FileProcessor


class XmlProcessor(FileProcessor):
    """Processes XML content and counts child records under the root."""

    def process(self, file_content: str) -> dict:
        try:
            root = ET.fromstring(file_content)
        except ET.ParseError as exc:
            raise FileProcessingError("Invalid XML") from exc

        return {"record_count": len(list(root))}
