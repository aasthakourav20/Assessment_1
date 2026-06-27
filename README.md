# File Processing Platform

A small Python implementation that validates and parses CSV, JSON, and XML content, then returns the number of records found.

## Setup

```bash
cd Task_1
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Application

Run the sample entry point:

```bash
python -m src.main
```

Use the public function from Python:

```python
from src.main import process_file

result = process_file("csv", "id,name\n1,John\n2,Mary")
print(result)  # {"record_count": 2}
```

## Run Tests

```bash
pytest
```

## Flow Diagram

```mermaid
flowchart TD
    A[Client calls process_file(file_type, file_content)] --> B{Is content empty?}
    B -- Yes --> C[Raise FileProcessingError: "File content cannot be empty"]
    B -- No --> D[ProcessorFactory resolves file type]
    D --> E{Processor found?}
    E -- No --> F[Raise FileProcessingError: "Unsupported file type"]
    E -- Yes --> G[Instantiate processor and call process(file_content)]
    G --> H[Processor validates and parses content]
    H --> I{Valid and parseable content?}
    I -- No --> J[Raise FileProcessingError with parser-specific message]
    I -- Yes --> K[Return {"record_count": N}]
    K --> L[Client receives record count]
```

## Design Patterns Used

- **Strategy Pattern**: Each file type has its own processor class implementing the same `process(file_content)` interface.
- **Factory Pattern**: `ProcessorFactory` selects the correct processor for the requested file type.
- **Registry-based extension**: New processors can be added by registering a file type and processor class through `ProcessorFactory.register_processor`.

## Adding a New File Type

Create a processor that implements `process(file_content)` and register it:

```python
from src.factory.processor_factory import ProcessorFactory


class YamlProcessor:
    def process(self, file_content):
        # validate, parse, and count YAML records
        return {"record_count": 0}


ProcessorFactory.register_processor("yaml", YamlProcessor)
```

No changes are required to `process_file`.

## Error Handling


The CSV, JSON, and XML processors each raise their own processing error class.
