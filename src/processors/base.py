"""Processor abstraction shared by all file types."""

from abc import ABC, abstractmethod


class FileProcessor(ABC):
    """Interface for validating and parsing a file format."""

    @abstractmethod
    def process(self, file_content: str) -> dict:
        """Validate, parse, and return processing metadata."""
