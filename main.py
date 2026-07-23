import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import StreamingResponse
from openai import OpenAI
import asyncio

load_dotenv()
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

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
    messages=[{"role":"system","content":"你是一个友好的ai助手"}]
    if req.history:
        for msg in req.history:
            if msg.get("role") in ("user","assistant") and msg.get("content"):
                messages.append(msg)
        
    messages.append({"role":"user","content":req.query})
    response = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages=messages,
        temperature=req.temperature,
    )
    result = response.choices[0].message.content
    return ChatResponse(
        answer=result,
        model=os.getenv("MODEL"),
        tokens_used=response.usage.total_tokens,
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
    messages=[{"role":"system","content":"你是一个友好的ai助手"}]
    if req.history:
        messages.extend(req.history)
    messages.append({"role":"user","content":req.query})
    response = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages=messages,
        temperature=req.temperature,
        stream=True
    )
    async def generate_1():
      for chunk in response:
          delta = chunk.choices[0].delta.content
          if delta:
              yield f"data:{delta}\n\n"
      yield "data:[DONE]\n\n"        
    return StreamingResponse(generate_1(),media_type="text/event-stream")          