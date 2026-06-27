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
