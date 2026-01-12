class IntentClassifier:
    """
    Local intent classifier (no API calls).
    Used for development when LLM quota is unavailable.
    """

    def classify(self, message: str) -> str:
        msg = message.lower()

        # Greeting intent
        if any(word in msg for word in ["hi", "hello", "hey"]):
            return "greeting"

        # High-intent lead signals
        high_intent_phrases = [
            "i want to try",
            "sign up",
            "get started",
            "buy",
            "purchase",
            "subscribe",
            "pro plan",
            "sounds good"
        ]

        if any(phrase in msg for phrase in high_intent_phrases):
            return "high_intent_lead"

        # Product or pricing inquiry
        pricing_keywords = [
            "price",
            "pricing",
            "cost",
            "plan",
            "features",
            "what does",
            "how much"
        ]

        if any(word in msg for word in pricing_keywords):
            return "product_or_pricing_inquiry"

        # Default fallback
        return "product_or_pricing_inquiry"
