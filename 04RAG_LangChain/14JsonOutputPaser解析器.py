from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
import langchain_core
#多模型执行链，用jsonOusputParser--》注意模型输入输出的兼容性
#创建所需解析器
str_parser =  StrOutputParser()
json_parser = JsonOutputParser()

#模型创建
model = ChatOpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen-max",  # 如果报错不存在，换成 qwen-max 或 qwen-plus
)

# 第一个提示词模板，
first_prompt = PromptTemplate.from_template(
"我邻居姓：{lastname}，刚生了{gender}，请帮忙起名字，并封装为json格式返回给我，要求key为name。"
)
# 第二个提示词模板
second_prompt = PromptTemplate.from_template(
"姓名：{name}，请帮我解析含义。"
)
# 构建链
#json_parser的输入要求：必须能找到一段合法的JSON格式
chain1 = first_prompt | model
chain2 = first_prompt | model | json_parser
res1 = chain1.invoke({"lastname": "张", "gender": "女儿"})
res2 = chain2.invoke({"lastname": "张", "gender": "女儿"})

chain = first_prompt | model | json_parser | second_prompt | model | str_parser
res = chain.invoke({"lastname": "张", "gender": "女儿"})
print(type(res1))
print(res1.content)
print(type(res2))
print(res2)
print(type(res))

for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk, end="", flush=True)
