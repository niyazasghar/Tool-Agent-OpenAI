# 07 - Tool-Calling Agent (Strict + Safe) — LangChain 1.x

This project is a **tool-calling AI agent** built with **LangChain 1.x** + **OpenAI** that can decide when to call tools and when not to.

It includes:
- ✅ Web search tool (DuckDuckGo)
- ✅ Calculator tool (multiply)
- ✅ Weather tool (mock)
- ✅ Messages-based agent loop (correct for LangChain 1.x)
- ✅ `.env` support for API keys

> Important: Many tutorials online use `AgentExecutor`, `agent_scratchpad`, `ChatPromptTemplate`.  
> Those are **old** patterns and will break on LangChain **1.x**.

---

## Project Structure

