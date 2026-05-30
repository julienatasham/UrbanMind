import datetime

from engine.llm import LLM
from engine.memory import Memory

from data.intelligence.traffic import NAIROBI_TRAFFIC
from data.intelligence.transport import NAIROBI_TRANSPORT
from data.intelligence.weather import NAIROBI_WEATHER


llm = LLM()
memory = Memory()


# -------------------------
# INTENT DETECTOR
# -------------------------
def detect_intent(text: str) -> str:
    text = text.lower()

    if any(w in text for w in ["traffic", "jam", "congestion", "road"]):
        return "traffic"

    if any(w in text for w in ["matatu", "bus", "uber", "taxi", "transport"]):
        return "transport"

    if any(w in text for w in ["rain", "weather", "climate"]):
        return "weather"

    return "general"


# -------------------------
# CONTEXT FETCHER
# -------------------------
def get_context(intent: str):
    if intent == "traffic":
        return NAIROBI_TRAFFIC
    if intent == "transport":
        return NAIROBI_TRANSPORT
    if intent == "weather":
        return NAIROBI_WEATHER
    return {}


# -------------------------
# CORE ENGINE
# -------------------------
def build_intelligence(user_input: str) -> str:
    """
    Streamlit entry point
    Returns structured intelligence report
    """

    now = datetime.datetime.now()

    intent = detect_intent(user_input)
    city_context = get_context(intent)

    memory_hits = memory.search(user_input)
    memory_context = "\n".join(memory_hits)

    prompt = f"""
FACT:
Current system time: {now}

CITY CONTEXT:
{city_context}

MEMORY CONTEXT:
{memory_context}

USER QUESTION:
{user_input}

INSTRUCTION:
Respond in structured format:

FACT:
MODEL:
PREDICTION:
UNKNOWN:
"""

    messages = [
        {
            "role": "system",
            "content": "You are UrbanMind, a Nairobi city intelligence engine."
        },
        {"role": "user", "content": prompt}
    ]

    reply = llm.respond(messages)

    memory.add("user", user_input)
    memory.add("assistant", reply)

    return reply


# -------------------------
# CLI MODE (optional)
# -------------------------
if __name__ == "__main__":

    print("UrbanMind CLI ready. Type 'exit' to stop.\n")

    while True:
        q = input("You: ")

        if q.lower() == "exit":
            break

        print("\n", build_intelligence(q), "\n")