# CyberForensics Pro

A web-based platform for managing email fraud investigations and digital evidence.

## Features
- Dashboard for case and evidence overview
- Create and manage investigations
- Add and view evidence
- FastAPI backend with SQLite database
- Modern, responsive frontend

## Getting Started

### Prerequisites
- Python 3.13+
- Node.js (optional, for frontend tooling)

### Backend Setup
1. Install dependencies:
   ```sh
   pip install fastapi uvicorn pydantic
   ```
2. Run the backend server:
   ```sh
   python -m uvicorn backend:app --reload
   ```
   The API will be available at `http://localhost:8000`.

### Frontend Usage
1. Open `index.html` in your browser.
2. The frontend will connect to the backend API for investigations and evidence management.

## API Endpoints
- `GET /investigations` - List all investigations
- `POST /investigations` - Add a new investigation
- `GET /evidence` - List all evidence
- `POST /evidence` - Add new evidence

## License
MIT
