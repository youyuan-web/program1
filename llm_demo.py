import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()#加载.env中的环境变量
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)
#调用大模型
response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {"role":"system","content":"你是一个友好的ai助手"},
        {"role":"user","content":"用一句话解释什么是RAG"}
    ],
)

print(response.choices[0].message.content)