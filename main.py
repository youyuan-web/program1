from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import StreamingResponse
import asyncio

app =  FastAPI(title="AI应用第一颗")

class  ChatRequest(BaseModel):
    query:str
    history:Optional[list[dict]]=None
    temperature:float = 0.7
class  ChatResponse(BaseModel):
    answer:str
    model:str
    tokens_used:int
class echoRequest(BaseModel):
    message:str
class echoResponse(BaseModel):
    Echo:str        

@app.get("/")
def root():
    return {"message":"Hello,AI 应用开发!"}
@app.get("/health")
def health_check():
    return {"status":"ok","version":"0.1.0"}
@app.post("/chat",response_model=ChatResponse)
def chat(req:ChatRequest):
    return ChatResponse(
         answer = f"收到你的问题:{req.query}",
         model = "mock-vl",
         tokens_used = len(req.query),
    )
@app.post("/echo",response_model = echoResponse)
def echo(req:echoRequest):
    return echoResponse(
        Echo = f"我说的是::{req.message}"
    )
@app.get("/stream")
async def stream_demo():
    async def generate():
        text = "你好,我是AI助手,很高兴为你服务!这是SSE流式输出的效果"
        for char in text:
            yield f"data:{char}\n\n"
            await asyncio.sleep(0.1)
        yield "data:[done]\n\n"
    return StreamingResponse(generate(),media_type="text/event-stream")
@app.post("/chat-stream")
async def demo(req:ChatRequest):
    async def generate_1():
        text_1 = f"{req.query}"
        for char1 in text_1:
            yield f"data:{char1}\n\n" 
            await asyncio.sleep(0.1)
        yield f"data:[done]\n\n"
    return StreamingResponse(generate_1(),media_type="text/event-stream")          