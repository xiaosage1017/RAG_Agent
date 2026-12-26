import os
from langchain_openai import OpenAIEmbeddings

# 创建模型对象，不传 model 默认是 text-embedding-3-small
# 这里指定百炼的嵌入模型
model = OpenAIEmbeddings(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="text-embedding-v1",  # 百炼默认嵌入模型，可按需换 text-embedding-v2/v3/v4
    check_embedding_ctx_length=False,  # 关键：禁止 LangChain 提前 token 化

)

# 不用 invoke stream
# embed_query、embed_documents
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你", "我稀饭你", "晚上吃啥"]))