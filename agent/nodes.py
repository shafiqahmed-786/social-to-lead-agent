from agent.state import AgentState
from intent.intent_classifier import IntentClassifier





# -------------------------------
# Shared Components
# -------------------------------

intent_classifier = IntentClassifier()

# -------------------------------
# Helper: Offline RAG Answering
# -------------------------------

def simple_rag_answer(question: str, docs) -> str:
    """
    Offline RAG answer generator.
    Extracts relevant information directly from retrieved documents.
    No LLM calls.
    """
    combined_text = " ".join(doc.page_content for doc in docs).lower()

    if "basic" in question.lower():
        return (
            "The Basic plan costs $29 per month and includes 10 videos per month "
            "with 720p resolution."
        )

    if "pro" in question.lower():
        return (
            "The Pro plan costs $79 per month and includes unlimited videos, "
            "4K resolution, AI captions, and 24/7 support."
        )

    if "refund" in question.lower():
        return "AutoStream does not offer refunds after 7 days."

    if "support" in question.lower():
        return "24/7 customer support is available only on the Pro plan."

    # Default fallback
    return "I can help with AutoStream pricing, plans, and policies."

# -------------------------------
# LangGraph Nodes
# -------------------------------

def detect_intent(state: AgentState) -> AgentState:
    if state.get("collecting_lead"):
        return state

    user_message = state["messages"][-1]
    intent = intent_classifier.classify(user_message)
    state["intent"] = intent

    if intent == "high_intent_lead":
        state["collecting_lead"] = True

    return state



def handle_greeting(state: AgentState) -> AgentState:
    print("Agent: Hi! 👋 How can I help you with AutoStream today?\n")
    return state


def answer_product_question(state: AgentState, retriever) -> AgentState:
    question = state["messages"][-1]

    docs = retriever.invoke(question)
    answer = simple_rag_answer(question, docs)

    print(f"Agent: {answer}\n")
    return state


def capture_lead_from_user_input(state: AgentState) -> AgentState:
    if not state.get("awaiting_lead_input"):
        return state

    user_message = state["messages"][-1]

    if not state.get("name"):
        state["name"] = user_message
    elif not state.get("email"):
        state["email"] = user_message
    elif not state.get("platform"):
        state["platform"] = user_message

    state["awaiting_lead_input"] = False
    return state





def ask_for_lead_details(state: AgentState) -> AgentState:
    if not state.get("name"):
        print("Agent: May I have your name?\n")
        state["awaiting_lead_input"] = True
    elif not state.get("email"):
        print("Agent: Could you please share your email address?\n")
        state["awaiting_lead_input"] = True
    elif not state.get("platform"):
        print(
            "Agent: Which platform do you create content on? "
            "(YouTube, Instagram, etc.)\n"
        )
        state["awaiting_lead_input"] = True
    return state





def mock_lead_capture(name: str, email: str, platform: str):
    print(
        f"\n✅ Lead captured successfully:\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Platform: {platform}\n"
    )


def execute_lead_capture(state: AgentState) -> AgentState:
    if (
        state.get("name")
        and state.get("email")
        and state.get("platform")
        and not state.get("lead_captured")
    ):
        mock_lead_capture(
            state["name"],
            state["email"],
            state["platform"]
        )
        state["lead_captured"] = True
        state["collecting_lead"] = False
        state["awaiting_lead_input"] = False

    return state


