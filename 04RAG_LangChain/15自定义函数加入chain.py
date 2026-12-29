import os

from langchain_core.runnables import RunnableLambda
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

model = ChatOpenAI(
    model="qwen-max",
    # api_key=os.getenv("DASHSCOPE_API_KEY"),   # 换成你的 key 环境变量
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

str_parser = StrOutputParser()

first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请帮忙起名字，仅生成一个名字，并告知我名字，不要额外信息。"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)
func = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})
chain = (
    first_prompt
    | model
    # | (lambda ai_msg: {"name": ai_msg.content})
    | func
    | second_prompt
    | model
    | str_parser
)

for chunk in chain.stream({"tname": "曹", "gender": "女孩"}):
    print(chunk, end="", flush=True)