from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
# StrOutputParser是LangChain内置的简单字符串解析器。
# 可以将AIMessage类型转换为基础字符串可以加入chain作为组件存在（Runnable接口子类）
# paser是一个aimessage解释器，将aimessage的text转化为str
parser = StrOutputParser()
prompt_template = PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}，你帮我起个名字，仅告诉我名字，无需其他内容。"
)
model = ChatOpenAI(
    model="qwen-max",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

chain = prompt_template | model | model | parser
res = chain.invoke({"lastname": "张", "gender": "女儿"})
print(type(res))
print(res)