## FastAPI Rate Limiting Service

### Features

- API key based access
- Fixed-window rate limiting
- Clean OpenAPI docs

### Run

pip install -r requirements.txt
uvicorn main:app --reload

### Example

curl -H "X-API-Key: test123" http://localhost:8000/api/consume
