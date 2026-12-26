import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# 初始化模型（使用阿里云百炼的 OpenAI 兼容端点）
chat = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    # base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",

    model="qwen3-max",  # 按你百炼控制台实际可用的模型名调整
)

# 准备消息list
messages = [
    SystemMessage(content="你是一名来自边塞的诗人"),
    HumanMessage(content="给我写一首唐诗"),
    AIMessage(content="锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦。"),
    HumanMessage(content="给予你上一首的格式，再来一首"),
]

# 流式输出，通过.content获取内容
for chunk in chat.stream(input=messages):
    print(chunk.content, end="", flush=True)