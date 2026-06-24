from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from contextlib import asynccontextmanager
from app.routers import chat
from app.config import settings
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"[start] {settings.app_name} started")
    yield
    print(f"[stop] {settings.app_name} stopped")

app = FastAPI(
    title=settings.app_name,
    description="AI-powered Data Analyst Agent (OpenAI)",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, tags=["Agent"])

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/health")
async def health():
    return {"status": "ok", "app": settings.app_name}

@app.get("/info")
async def info():
    return {
        "app": settings.app_name,
        "model": settings.model,
        "version": "1.0.0",
        "endpoints": ["/", "/api/chat", "/api/chat/upload", "/api/suggestions", "/health", "/docs"]
    }

@app.get("/", response_class=HTMLResponse)
async def root():
    html_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    with open(html_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())
