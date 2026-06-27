from src.exceptions import FileProcessingError
from src.factory.processor_factory import ProcessorFactory


def process_file(file_type: str, file_content: str) -> dict:
    """Process file content and return the number of records found."""
    if file_content is None or not str(file_content).strip():
        raise FileProcessingError("File content cannot be empty")

    processor = ProcessorFactory.get_processor(file_type)
    return processor.process(file_content)


if __name__ == "__main__":
    sample_csv = "id,name\n1,John\n2,Mary"
    print(process_file("csv", sample_csv))
    
    sample_json = '[{ "id": 1 }, { "id": 2 }]'
    print(process_file("json", sample_json))
    
    sample_xml = "<records><record><id>1</id></record><record><id>2</id></record></records>"
    print(process_file("xml", sample_xml))
