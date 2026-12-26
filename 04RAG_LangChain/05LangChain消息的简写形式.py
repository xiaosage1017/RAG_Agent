import os
from langchain_openai import ChatOpenAI

# 初始化模型（使用阿里云百炼的 OpenAI 兼容端点）
chat = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3-max",
)

# 简写消息list：用 (role, content) 元组
# 这种简写的形式更利于占位符替换，本质是LangChain内部转化为maeeage
messages = [
    ("system", "你是一名来自边塞的诗人"),
    ("human", "给我写一首唐诗"),
    ("ai", "锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦。"),
    ("human", "给予你上一首的格式，再来一首"),
]

# 流式输出，通过.content获取内容
for chunk in chat.stream(input=messages):
    print(chunk.content, end="", flush=True)