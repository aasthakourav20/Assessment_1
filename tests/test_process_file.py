"""Unit tests for file processing behavior."""

import pytest

from src.exceptions import FileProcessingError
from src.main import process_file


def test_process_csv_returns_data_row_count():
    content = "id,name\n1,John\n2,Mary"

    assert process_file("csv", content) == {"record_count": 2}


def test_process_json_returns_array_length():
    content = '[{"id": 1}, {"id": 2}]'

    assert process_file("json", content) == {"record_count": 2}


def test_process_xml_returns_child_record_count():
    content = "<records><record><id>1</id></record><record><id>2</id></record></records>"

    assert process_file("xml", content) == {"record_count": 2}


def test_unsupported_file_type_raises_meaningful_error():
    with pytest.raises(FileProcessingError, match="Unsupported file type: yaml"):
        process_file("yaml", "id: 1")


@pytest.mark.parametrize("empty_content", ["", "   ", None])
def test_empty_content_raises_meaningful_error(empty_content):
    with pytest.raises(FileProcessingError, match="File content cannot be empty"):
        process_file("csv", empty_content)


def test_malformed_json_raises_meaningful_error():
    with pytest.raises(FileProcessingError, match="Invalid JSON"):
        process_file("json", '[{"id": 1}')


def test_malformed_xml_raises_meaningful_error():
    with pytest.raises(FileProcessingError, match="Invalid XML"):
        process_file("xml", "<records><record></records>")


def test_json_object_is_rejected_because_records_must_be_array():
    with pytest.raises(FileProcessingError, match="JSON content must be an array of records"):
        process_file("json", '{"id": 1}')


def test_csv_with_only_header_has_zero_records():
    assert process_file("csv", "id,name") == {"record_count": 0}
