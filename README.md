# AI Code Reviewer

AI Code Reviewer is a backend application designed to automatically analyze Python code and identify potential issues related to code quality, security, complexity, and SOLID principles.

The project combines deterministic static analysis using Python's AST with AI-generated summaries and improvement suggestions.

## Features

- Python static code analysis
- Code quality analysis
- Security vulnerability detection
- Complexity analysis
- SOLID principles analysis
- Score generation for each analysis category
- AI-generated review summaries
- AI-generated improvement suggestions
- REST API built with FastAPI
- Docker support

## How It Works

The application does not rely on AI to perform the main code analysis.

Python code is first processed locally using AST-based analyzers. The detected issues and calculated metrics are then scored by the application.

The AI receives the static analysis context and is primarily responsible for generating a human-friendly summary and improvement suggestions.

```text
Python Code
    ↓
Static Analysis (AST)
    ↓
Quality / Security / Complexity / SOLID
    ↓
Review Scoring
    ↓
AI Review
    ↓
Summary + Suggestions
    ↓
API Response
```

## Analysis Categories

### Quality

Detects issues such as:

- Missing type annotations
- Functions with too many arguments
- Long functions
- Short variable names
- TODO and FIXME comments

### Security

Detects potentially dangerous patterns such as:

- `eval`
- `exec`
- `subprocess` with `shell=True`
- Broad `Exception` handling

### Complexity

Evaluates metrics such as:

- Number of lines
- Number of functions
- Number of classes
- Conditionals
- Loops

### SOLID

Currently analyzes heuristics related to:

- Single Responsibility Principle (SRP)
- Open/Closed Principle (OCP)
- Dependency Inversion Principle (DIP)

Examples include:

- Classes with too many methods
- Classes with too many public methods
- Large classes
- Literal-driven branching
- Concrete dependencies instantiated inside constructors

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Python AST
- OpenAI API
- Poetry
- Uvicorn
- Docker

## Project Structure

```text
app/
├── analyzers/
│   ├── complexity_analyzer.py
│   ├── quality_analyzer.py
│   ├── security_analyzer.py
│   └── solid_analyzer.py
│
├── routes/
│   ├── health/
│   └── reviews/
│
├── scoring/
├── services/
├── workflows/
└── main.py
```

The application follows a layered architecture approximately structured as:

```text
Route
  ↓
Controller
  ↓
Service
  ↓
Workflow
  ↓
Analyzers
  ↓
Scoring
  ↓
AI Provider
  ↓
Response DTO
```

## API

The main review endpoint is:

```http
POST /api/v1/reviews
```

Example request:

```json
{
  "code": "def hello() -> None:\n    print(\"Hello World\")",
  "language": "python"
}
```

Example response:

```json
{
  "summary": "The code has a simple and clear structure.",
  "quality_score": 100,
  "solid_score": 100,
  "complexity_score": 100,
  "security_score": 100,
  "complexity": {
    "line_count": 2,
    "function_count": 1,
    "class_count": 0,
    "conditional_count": 0,
    "loop_count": 0
  },
  "security": {
    "issue_count": 0,
    "issues": []
  },
  "quality": {
    "issue_count": 0,
    "issues": []
  },
  "solid": {
    "issue_count": 0,
    "issues": []
  },
  "suggestions": []
}
```

## Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Do not commit the `.env` file.

## Running Locally

Install the dependencies:

```bash
poetry install
```

Start the API:

```bash
poetry run uvicorn app.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Swagger documentation:

```text
http://localhost:8000/docs
```

## Running with Docker

Build the image:

```bash
docker build -t ai-code-reviewer-backend .
```

Run the container:

```bash
docker run --rm \
  --env-file .env \
  -p 8000:8000 \
  ai-code-reviewer-backend
```

The API will be available at:

```text
http://localhost:8000
```

## Full Application

The project also has a separate frontend built with Next.js.

The complete application can be executed using Docker Compose through the infrastructure repository:

```text
ai-code-reviewer
ai-code-reviewer-frontend
ai-code-reviewer-infra
```

The architecture is:

```text
Browser
   ↓
Next.js Frontend
   ↓
FastAPI Backend
   ↓
Static Analyzers
   ↓
Review Scoring
   ↓
OpenAI API
```

## Current Status

The project currently supports end-to-end Python code reviews including:

- Static analysis
- Category scoring
- AI-generated summaries
- AI-generated suggestions
- Web interface integration
- Dockerized backend
- Dockerized frontend
- Docker Compose orchestration

## Future Improvements

Possible future improvements include:

- Additional SOLID analysis rules
- Liskov Substitution Principle analysis
- Interface Segregation Principle analysis
- More advanced complexity metrics
- Additional security rules
- Improved scoring calibration
- Support for additional programming languages
- Automated test coverage expansion

## Disclaimer

The analysis is intended to assist developers during code review and learning. Static analysis heuristics and AI-generated suggestions should not replace professional security audits or human code review.