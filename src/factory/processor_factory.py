"""Factory responsible for resolving processors by file type."""

from src.exceptions import FileProcessingError
from src.processors.csv_processor import CsvProcessor
from src.processors.json_processor import JsonProcessor
from src.processors.xml_processor import XmlProcessor


class ProcessorFactory:
    """Registry-backed processor factory."""

    _processors = {
        "csv": CsvProcessor,
        "json": JsonProcessor,
        "xml": XmlProcessor,
    }

    @classmethod
    def get_processor(cls, file_type: str):
        normalized_type = file_type.strip().lower() if file_type else ""
        processor_class = cls._processors.get(normalized_type)

        if processor_class is None:
            raise FileProcessingError(f"Unsupported file type: {file_type}")

        return processor_class()

    @classmethod
    def register_processor(cls, file_type: str, processor_class) -> None:
        """Register a new processor without changing factory lookup logic."""
        cls._processors[file_type.strip().lower()] = processor_class
