import os
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),  # 或直接填你的 key
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen-max",
)

# 通过 stream 方法获得流式输出
res = model.stream(input="你是谁呀能做什么？")

for chunk in res:
    print(chunk.content, end="", flush=True)