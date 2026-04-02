# Product Explorer & Resilient Logger
This module handles real-world scenarios: interacting with external APIs and managing file persistence.

### Technical Highlights:
- **API Integration:** Using `requests` to fetch data from DummyJSON, including GET/POST methods and query parameters.
- **Error Handling:** Robust `try-except` blocks for ConnectionErrors, Timeouts, and 404 status codes.
- **File I/O:** Reading and writing to `.txt` files with specific encodings.
- **Automated Logging:** A custom logging function that appends timestamped error messages to `error_log.txt`.

