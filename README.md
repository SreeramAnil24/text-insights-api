# Text Insights API

Analyzes text: word count, top keywords, and sentiment. A Python FastAPI service does the analysis, and a C# console app (`TextInsights.Client`) calls it.

## Project layout
```
Project/
├── main.py              # FastAPI app (/health, /analyze)
├── analyzer.py          # word_count, top_keywords, sentiment
├── pyproject.toml       # Python dependencies and pytest settings
├── uv.lock              # locked dependency versions
├── Test/
│   └── analyser_test.py # pytest tests for analyzer.py
└── TextInsights.Client/
    ├── Program.cs       # console app that calls POST /analyze
    └── TextInsights.Client.csproj
```

## Prerequisites
- Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- .NET 8 SDK or later

## Run the Python service
From the project root (the folder containing `main.py`):
```
uv run fastapi run main.py
```
The service runs on port 8000 (http://127.0.0.1:8000).
Then open http://127.0.0.1:8000/docs

## Run the tests
From the project root:
```
uv run pytest
```

## Run the C# client
With the Python service still running:
```
cd TextInsights.Client
dotnet run
```

## Sample request and response
```
POST /analyze
{"text": "i am a happy person"}
```
Response:
```json
{"word_count":5,"top_keywords":["happy","person"],"sentiment":"positive"}
```
