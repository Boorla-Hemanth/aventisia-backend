# GitHub Cloud Connector (FastAPI)

## Setup
1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Create .env file:
   GITHUB_TOKEN=your_token

## Environment Setup

1. Copy the example file:
   cp .env.example .env

2. Add your GitHub token:
   GITHUB_TOKEN=your_actual_token

⚠️ Do NOT commit `.env` file

## Run
uvicorn app.main:app --reload

## Security

- GitHub token is stored in `.env`
- `.env` is excluded using `.gitignore`
- Token is never hardcoded in source code
- Do NOT share your token publicly

## Endpoints
- GET /api/repos/{username}
- POST /api/create-issue
- GET /api/list-issues/{owner}/{repo}
- GET /api/commits/{owner}/{repo}

## Features
✔ GitHub API integration  
✔ Secure token handling  
✔ REST API endpoints  
✔ Error handling  
