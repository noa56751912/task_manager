from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware # 1. ייבוא הכלי
from agent_service import agent

app = FastAPI()

class Message(BaseModel):
    message: str
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # מאפשר גישה מכל מקור - פותר בעיות זיהוי של localhost/127.0.0.1
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/agent")
async def handle_agent_request(data: Message):
    """
    POST endpoint that receives a message from the client and calls the agent.
    
    Args:
        data: A JSON object containing the 'message' field
        
    Returns:
        The response from the agent
    """
    response = agent(data.message)
    return {"response": response}

@app.get("/")
async def root():
    return {"message": "Task Management Agent API"}
