from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from app.agent.service import chat_with_aura
from app.api.webhook import router as webhook_router
from app.scheduler import start_scheduler
app = FastAPI()
@app.on_event("startup")
def startup_event():
    start_scheduler()
app.include_router(webhook_router)
class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1)
    message: str = Field(min_length=1)

    @field_validator("user_id", "message")
    @classmethod
    def validate_not_blank(cls, value):
        if not value.strip():
            raise ValueError(
                "This field cannot be empty or contain only spaces"
            )
        return value
    
@app.get("/")
def read_root():
    return {
    "message": "AURA is alive!",
    "status": "running"
}   
    
@app.post("/chat")
def chat(request: ChatRequest):

    response = chat_with_aura(
        user_id=request.user_id,
        message=request.message
    )

    return {
        "response": response
    }