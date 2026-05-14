import uuid
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent.react_agent import ReactAgent

app = FastAPI(title="畅扫机器人智能客服")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = ReactAgent()

conversation_store: dict[str, list[dict]] = {}
MAX_HISTORY = 20


class ChatRequest(BaseModel):
    message: str
    session_id: str = ""


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "畅扫机器人智能客服"}


@app.post("/api/chat")
async def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())

    if session_id not in conversation_store:
        conversation_store[session_id] = []

    history = conversation_store[session_id]
    messages = history + [{"role": "user", "content": request.message}]
    if len(messages) > MAX_HISTORY:
        messages = messages[-MAX_HISTORY:]

    full_response = []

    def generate():
        try:
            for chunk in agent.chat_stream(messages):
                full_response.append(chunk)
                yield f"data: {chunk}\n\n"
            yield "data: [DONE]\n\n"
            conversation_store[session_id] = messages + [
                {"role": "assistant", "content": "".join(full_response)}
            ]
        except Exception as e:
            yield f"data: 抱歉，服务暂时不可用：{str(e)}\n\n"
            yield "data: [DONE]\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@app.delete("/api/chat/{session_id}")
async def clear_conversation(session_id: str):
    conversation_store.pop(session_id, None)
    return {"status": "ok", "message": "对话已清除"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
