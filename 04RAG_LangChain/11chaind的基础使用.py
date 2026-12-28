from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

# 1. 定义提示词模板（这部分保持不变）
chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，可以作诗。"),
        MessagesPlaceholder("history"),
        ("human", "请再来一首唐诗"),
    ]
)

# 2. 历史对话数据（这部分保持不变）
history_data = [
    ("human", "你来写一个唐诗"),
    ("ai", "床前明月光，疑是地上霜，举头望明月，低头思故乡"),
    ("human", "好诗再来一个"),
    ("ai", "锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦"),
]

# 3. 替换模型为 OpenAI
model = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.8-max",  # 如果报错不存在，换成 qwen-max 或 qwen-plus
)


# 4. 组成链（保持不变）
chain = chat_prompt_template | model
print(type(chain))#返回RunnableSequence
# 5. 调用并打印结果（保持不变）
res = chain.invoke({"history": history_data})
print(type(res))#返回AIMessage
print(res.content)
print(type(res.content))