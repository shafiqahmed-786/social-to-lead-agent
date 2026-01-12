# Social-to-Lead Agentic Workflow – AutoStream

This project implements a **stateful, agentic conversational AI** for a fictional SaaS product called **AutoStream**, built as part of the **Machine Learning Intern assignment for ServiceHive**.

The agent is designed to go beyond simple Q&A by:
- Understanding user intent
- Answering product questions using a local knowledge base (RAG)
- Identifying high-intent users
- Collecting lead information in a controlled, multi-turn workflow
- Triggering backend actions only when all required data is available

---

## 🧠 Architecture Overview

### Why LangGraph?
LangGraph was chosen because it enables **explicit stateful workflows**, which are essential for building real-world agentic systems. Unlike traditional chatbots, this agent must:
- Maintain memory across multiple turns
- Change behavior once a task (lead capture) begins
- Prevent premature tool execution

LangGraph allows each step (intent detection, RAG answering, lead collection, tool execution) to be modeled as a **node in a directed graph**, making the agent’s behavior deterministic, debuggable, and production-ready.

---

### State Management
The agent maintains a shared state containing:
- Conversation history
- Detected intent
- Lead fields (name, email, platform)
- Control flags (`collecting_lead`, `awaiting_lead_input`)

Once a user shows high intent, the agent **locks into a lead-collection mode**, ensuring intent detection does not override the ongoing task. This guarantees correct multi-turn behavior.

---

### Retrieval-Augmented Generation (RAG)
Product knowledge (pricing, features, policies) is stored locally in a Markdown file and loaded into a vector store. When users ask product-related questions, relevant context is retrieved and used to generate grounded responses, preventing hallucinations.

---

### Tool Execution Safety
The mock lead capture function is executed **only when all required fields are collected**. This ensures backend actions are triggered safely and mirrors real production constraints.

---

## 📲 WhatsApp Integration (Conceptual Design)

This agent can be integrated with WhatsApp using the **WhatsApp Business API** in a webhook-based architecture.

Incoming WhatsApp messages would be received via a webhook endpoint hosted on a backend service (e.g., FastAPI or Flask). Each message payload would be parsed to extract the user’s text and phone number, which would then be passed to the agent for processing.

Since the agent is designed to be **channel-agnostic**, the core logic remains unchanged. Only the input/output layer is adapted:
- WhatsApp messages act as user input
- Agent responses are sent back using WhatsApp’s Send Message API

User state is maintained per phone number to support multi-turn conversations and lead collection. This approach allows the same agent to be deployed across multiple channels (CLI, WhatsApp, web chat) without modifying internal logic.

---

## 🧪 Notes on Development

During local development, API-dependent components were designed to be easily swappable with offline fallbacks to avoid blocking progress due to API quota limitations. The final architecture supports LLM-based components for production usage without changing the agent workflow.


## ▶️ How to Run Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
