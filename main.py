from dotenv import load_dotenv
load_dotenv()

from rag.loader import load_and_split_documents
from rag.vectorstore import create_vectorstore
from rag.retriever import get_retriever
from agent.graph import build_graph

# ---- RAG Setup ----
docs = load_and_split_documents("data/knowledge_base.md")
vectorstore = create_vectorstore(docs)
retriever = get_retriever(vectorstore)

# ---- Build Agent ----
app = build_graph(retriever)

# ---- Initial State ----
state = {
    "messages": [],
    "intent": None,
    "name": None,
    "email": None,
    "platform": None,
    "collecting_lead": False,
    "awaiting_lead_input": False,
    "lead_captured": False,
}

print("\nAutoStream Agent (Day 2)")
print("Type 'exit' to quit\n")

# ---- CLI Loop ----
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    state["messages"].append(user_input)
    state = app.invoke(state)

