# Application Flow Diagram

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

## Notes

- `process_file` checks for empty content first.
- `ProcessorFactory` selects the correct processor based on normalized file type.
- Each processor handles format-specific validation and parsing.
- Parsing failures raise `FileProcessingError` with messages like `Invalid JSON`, `Invalid XML`, or `CSV must contain a header row`.
- Successful processing returns a JSON-compatible dictionary with `record_count`.
