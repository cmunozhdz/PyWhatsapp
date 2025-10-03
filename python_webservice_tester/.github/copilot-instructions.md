# Copilot Instructions for python-webservice-tester

## Overview
This project is a Python-based tester for a SOAP web service. It uses the `zeep` library to interact with the service and is organized for clarity and extensibility.

## Architecture
- **src/main.py**: Entry point. Initializes the SOAP client and iterates over a list of employee IDs, calling the web service for each.
- **src/utils/webservice_client.py**: Contains the `WebServiceClient` class, which wraps SOAP client logic and provides utility methods for request/response handling.
- **requirements.txt**: Lists dependencies (`zeep`, `requests`).
- **Wtest/TestSVC.py**: (Currently empty) Intended for additional or experimental test scripts.

## Key Patterns & Conventions
- All SOAP interactions should use the `WebServiceClient` class for consistency and error handling.
- The WSDL URL is hardcoded in `main.py` but can be parameterized for flexibility.
- Use static methods in `WebServiceClient` for request/response transformation logic.
- Print statements are used for output; consider redirecting to logs for production use.

## Developer Workflows
- **Install dependencies:**
  ```bash
  pip install -r requirements.txt
  ```
- **Run main test:**
  ```bash
  python src/main.py
  ```
- **Add new service calls:**
  - Extend `WebServiceClient` with new methods if needed.
  - Add new test scripts in `Wtest/` for isolated experiments.

## Integration & Dependencies
- Relies on external SOAP service at the WSDL URL in `main.py`.
- Uses `zeep` for SOAP and `requests` for HTTP (if needed).

## Examples
- To call a new SOAP method:
  ```python
  client = WebServiceClient(wsdl_url)
  response = client.call_service('MethodName', param1=value1)
  ```
- To add a new test, create a script in `Wtest/` and import from `src/utils/webservice_client.py`.

## Project-Specific Notes
- No custom build or test runners; all scripts are run directly with Python.
- No database or persistent storage is used.
- All configuration is currently hardcoded; refactor to use environment variables or config files for production.

---
For more details, see `README.md` and source files in `src/`.
