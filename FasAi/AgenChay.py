from time import sleep

import pydantic
import fastapi
from fastapi import FastAPI
from pydantic import Field
from pydantic.v1 import BaseModel
from uvicorn.loops import asyncio

app = FastAPI ()

class AgentChat(BaseModel):
    question: str = Field(...,min_length=3),
    model_name : str = Field('gpt-3.5'),
    enable_tool: bool = Field(False)

@app.get('/agent/chat')
async def agen_chat(agentchat: AgentChat):
    await asyncio.sleep(1)
    return {
        "question" : agentchat.question,
        "model_name" : agentchat.model_name,
        "enable_tool" : agentchat.enable_tool,
        "answer": "I don't know"
    }

