from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Request
from app.models.chat import ChatRequest, ChatResponse
from app.services.agent_service import chat, chat_with_file
from typing import Optional
import json, uuid

router = APIRouter(prefix="/api")

def extract_api_key(request: Request, form_key: str = "") -> str:
    return (
        form_key
        or request.headers.get("X-API-Key", "")
        or request.headers.get("Authorization", "").replace("Bearer ", "")
    )

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest, request: Request):
    try:
        api_key = extract_api_key(request)
        messages = [{"role": m.role, "content": m.content} for m in req.messages]
        reply = chat(messages, api_key=api_key)
        return ChatResponse(reply=reply, session_id=req.session_id or str(uuid.uuid4()))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

@router.post("/chat/upload")
async def chat_with_upload(
    request: Request,
    message: str = Form(...),
    session_id: str = Form(default="default"),
    history: str = Form(default="[]"),
    api_key_form: str = Form(default="", alias="api_key"),
    file: Optional[UploadFile] = File(None),
):
    try:
        api_key = extract_api_key(request, api_key_form)
        messages = json.loads(history)
        messages.append({"role": "user", "content": message})
        if file:
            content = await file.read()
            text = content.decode("utf-8", errors="replace")
            reply = chat_with_file(messages, text, file.filename, api_key=api_key)
        else:
            reply = chat(messages, api_key=api_key)
        return {"reply": reply, "session_id": session_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.get("/suggestions")
async def suggestions():
    return {"suggestions": [
        "Explain the difference between precision and recall",
        "Write Python code to clean a CSV with missing values",
        "How do I detect outliers in a dataset?",
        "What SQL query finds the top 10 customers by revenue?",
        "Explain overfitting and how to prevent it",
        "How does XGBoost work?",
        "Write code to plot a confusion matrix with matplotlib",
        "What metrics should I use for an imbalanced dataset?",
    ]}
