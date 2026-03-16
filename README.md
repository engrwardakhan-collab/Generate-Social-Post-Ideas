# FastAPI Social Post Ideas App — Better UI Version

This version keeps the same API endpoint and adds a clean browser UI at:

`http://127.0.0.1:8000/`

## What changed

- Added a polished landing page UI
- Added a form for business name and business type
- Added inline result cards for the 3 ideas
- Added loading, success, and error states
- Kept Swagger docs available at `/docs`

## Run locally

### 1) Create and activate virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install requirements

```bash
pip install -r requirements.txt
```

### 3) Set API key

#### All platforms

Create a file named `.env` in the project root and add your API key:

```
OPENAI_API_KEY=your_api_key_here
```

### 4) Run app

```bash
uvicorn generate_ideas_app_better_ui:app --reload
```

### 5) Open in browser

Main UI:

`http://127.0.0.1:8000/`

Swagger docs:

`http://127.0.0.1:8000/docs`

## API Usage

### Endpoint: `POST /generate-ideas`

Generates three social media post ideas based on business name and type.

**Request Body:**

```json
{
  "business_name": "Luna Cafe",
  "business_type": "coffee shop"
}
```

**Response:**

```json
{
  "ideas": [
    "Idea 1",
    "Idea 2",
    "Idea 3"
  ]
}
```

## Example input

```json
{
  "business_name": "Luna Cafe",
  "business_type": "coffee shop"
}
```

