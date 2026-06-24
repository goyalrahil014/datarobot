# Data Analyst Agent

An AI-powered data analyst deployed on DataRobot.

## Structure
```
app/
  main.py                    - FastAPI app
  config.py                  - Settings (.env)
  routers/chat.py            - /api/chat, /api/chat/upload
  models/chat.py             - Pydantic models
  services/agent_service.py  - Claude API integration
  static/index.html          - Agent UI
start-app.sh                 - DataRobot startup script
requirements.txt
```

## Endpoints
- GET  /          → Agent UI
- POST /api/chat  → Chat with agent (JSON)
- POST /api/chat/upload → Chat + file upload (multipart)
- GET  /api/suggestions → Suggested prompts
- GET  /health    → Health check
- GET  /docs      → Swagger UI

## Setup
1. Copy .env.example → .env
2. Add your ANTHROPIC_API_KEY
3. Run: ./start-app.sh
