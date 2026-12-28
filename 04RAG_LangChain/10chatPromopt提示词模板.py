import os
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，可以作诗。"),
        MessagesPlaceholder("history"),
        ("human", "请再来一首唐诗"),
    ]
)

history_data = [
    ("human", "你来写一个唐诗"),
    ("ai", "床前明月光，疑是地上霜，举头望明月，低头思故乡"),
    ("human", "好诗再来一个"),
    ("ai", "锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦"),
]

# 初始化模型（阿里云百炼 OpenAI 兼容端点）
model = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.8-max",  # 如果报错不存在，换成 qwen-max 或 qwen-plus
)

# 推荐：直接链式调用，保留消息角色结构（不要 to_string）
# chain = chat_prompt_template | model
# res = chain.invoke({"history": history_data})
# print(res.content, type(res))

# 或者分步写法：
prompt_value = chat_prompt_template.invoke({"history": history_data})
res = model.invoke(prompt_value)
print(res.content, type(res))