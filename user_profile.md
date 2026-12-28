# 学习者画像

**当前阶段：** 零基础入门；截至 2026-12-27，已跟练 OpenAI SDK、Few-shot 和 LangChain 基础组件。

## 当前技能

以下根据 [2026-12-26 学习日报](notes/daily_md/2026-12-26.md)、[2026-12-27 学习日报](notes/daily_md/2026-12-27.md)和两日 Python 练习代码（以代码为准）整理，只表示已经跟练过，不代表已验证能独立完成。

### OpenAI SDK 与提示词

- **模型调用：** 创建 OpenAI SDK 客户端，发送消息、传入历史对话并读取回复。
- **流式输出：** 用 `stream=True` 逐块读取回复，用 `end` 控制分隔、用 `flush=True` 立即刷新；在思考模型示例中用状态标记区分 `reasoning_content` 和正文 `content`。
- **Few-shot 提示词：** 准备输入和答案示例，用于文本分类、文本匹配和字段抽取。
- **JSON：** 用 `json.dumps`（可加 `ensure_ascii=False`）和 `json.loads` 在 Python 数据与 JSON 字符串之间转换。

### LangChain 与 RAG 基础（2026-12-27）

- **LangChain 调用模型：** 用 `ChatOpenAI` 配置 OpenAI 兼容端点；`invoke()` 返回 `AIMessage`，从 `.content` 取正文；`stream()` 逐块返回回复，遍历打印 `chunk.content`。见 [LangChain 流式输出](04RAG_LangChain/03LangChain的流式输出.py)。
- **聊天消息：** 用 `SystemMessage`、`HumanMessage`、`AIMessage` 组织消息列表以传入历史对话，也可用 `("system", "...")`、`("human", "...")`、`("ai", "...")` 的 `(role, content)` 元组简写。见[消息对象练习](04RAG_LangChain/04调用聊天语言模型.py)和[元组简写练习](04RAG_LangChain/05LangChain消息的简写形式.py)。
- **通用提示词模板：** 用 `PromptTemplate.from_template()` 定义带 `{变量}` 的模板；用 `prompt_template | model` 把模板与模型串联，再 `chain.invoke(input={...})` 取得 `AIMessage.content`。见[通用提示词模板](04RAG_LangChain/07通用提示词模板.py)。
- **Few-shot 提示词模板：** 用 `FewShotPromptTemplate` 组合示例模板 `example_prompt`、示例数据 `examples`、`prefix`、`suffix` 和 `input_variables`；`invoke()` 后用 `.to_string()` 生成完整提示词，再交给 `ChatOpenAI.invoke()`。见 [Few-shot 提示词模板](04RAG_LangChain/08FewShot提示词模板.py)。
- **模板的 `format` 与 `invoke`：** `PromptTemplate.format(...)` 直接返回 `str`；`PromptTemplate.invoke({...})` 返回 `StringPromptValue`。见[format 与 invoke](04RAG_LangChain/09模板类的format与invoke方法.py)。
- **嵌入模型调用：** 用 `OpenAIEmbeddings` 配置兼容端点和嵌入模型；`embed_query()` 返回单条文本的向量，`embed_documents()` 返回多条文本的向量列表。见[嵌入模型练习](04RAG_LangChain/06LangChain访问阿里云嵌入模型.py)。
- **余弦相似度：** 用 NumPy 计算点积和 L2 范数，按“点积 ÷ 两向量范数之积”得到余弦相似度；练习中校验维度一致且非零向量，并了解分数可用于匹配和检索。见[余弦相似度练习](04RAG_LangChain/01余弦相似度.py)。

### 消息模板与链（2026-12-27）

- **聊天提示词模板与历史占位：** 用 `ChatPromptTemplate.from_messages()` 把 `system`、`human` 等角色消息组织成聊天模板，用 `MessagesPlaceholder("history")` 预留历史消息位置；向模板传入 `history_data` 后保留消息角色，再交给 `model.invoke()` 取得 `AIMessage.content`。见 [ChatPromptTemplate 练习](04RAG_LangChain/10chatPromopt提示词模板.py)。
- **LangChain 链式调用：** 用 `chat_prompt_template | model` 把模板与模型串成链，`type(chain)` 为 `RunnableSequence`；`chain.invoke({"history": history_data})` 返回 `AIMessage`，其 `.content` 为正文字符串。见 [Chain 的基础使用](04RAG_LangChain/11chaind的基础使用.py)。
- **Python `|` 运算符重载（扩展理解）：** 在自定义类中重写 `__or__`，让 `a | b | c` 能链式组合；第一次 `a | b` 返回的 `MySequence` 也重写 `__or__`，追加新对象后返回自身。借此理解 LangChain 管道符背后的 Python 机制。见 [Python 或运算符重写](<04RAG_LangChain/12[扩展]python或运算符重写.py>)。

**当前边界：** 以上是组件级跟练；现有文档和代码里还没有向量数据库、完整 RAG 检索链、工具调用或 Agent 的实践证据。
