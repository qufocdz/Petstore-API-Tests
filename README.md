# Petstore API Tests

This repository contains automated tests for the [Swagger Petstore API](https://petstore.swagger.io/). Tests are written in **Python** using **pytest** and cover user, pet, and store endpoints with both positive and negative scenarios.

---

## Requirements
- Python 3.7+

## Installing Instructions
1. **Clone the repository**:
   ```bash
   git clone https://github.com/qufocdz/Petstore-API-Tests.git
   cd Petstore-API-Tests
   ```

2. **Create and activate a virtual environment** (optional but recommended):
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Tests

To run **all tests**:

```bash
pytest -v
```

To run tests in a specific file:

```bash
pytest -v test_user_endpoints.py
```
