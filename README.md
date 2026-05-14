扫地机器人智能客服 Agent                                             | 个人全栈开发
技术栈： LangChain + LangGraph + Python + Vue3 + FastAPI + Qwen3-max API + Docker
项目背景： 针对传统客服无法结合多源数据（地理位置、天气、用户使用记录）提供个性化回答的痛点，独立设计开发具备自主推理能力的智能客服 Agent，支持 RAG 知识库检索、外部 API 调用与个性化报告生成。
项目内容：
•	基于 LangChain+LangGraph 搭建 ReAct 架构，封装天气查询、IP 定位、RAG 检索等 7 类原子化工具，实现运行时 Prompt 动态切换，让 Agent 自主规划工具调用链，无需硬编码业务逻辑。
•	自研高性能 RAG 流水线，集成 Chroma 向量库、DashScope 嵌入模型，引入 MD5 去重与 RecursiveCharacterTextSplitter 切片策略，搭建量化评测体系持续优化检索效果。
•	开发 Vue3 前端交互页面与 FastAPI 后端服务，实现前后端分离部署，项目最终稳定运行于 Docker 容器环境。
项目成果：
•	Agent 可自主判断用户意图并组合多工具调用，在非明确参数场景下自动补全参数，实现从用户提问到环境适配建议的端到端闭环。
•	优化后客服响应准确率提升，能替代人工客服处理 80% 以上的常规咨询。
