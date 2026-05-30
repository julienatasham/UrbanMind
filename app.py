# app.py

import streamlit as st
from engine.chat import build_intelligence

st.set_page_config(page_title="UrbanMind", layout="centered")

st.title("🌆 UrbanMind City Intelligence Engine")


# -------------------------
# SESSION STATE
# -------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []


# -------------------------
# INPUT
# -------------------------
user_input = st.text_input("Ask about Nairobi traffic, weather, transport...")

if user_input:

    response = build_intelligence(user_input)

    st.session_state.chat.append((user_input, response))


# -------------------------
# DISPLAY CHAT
# -------------------------
for user, bot in reversed(st.session_state.chat):

    st.markdown("### 🧑 You")
    st.write(user)

    st.markdown("### 🌆 UrbanMind")

    st.code(bot)


# -------------------------
# INTELLIGENCE PARSER (FIXED)
# -------------------------
def parse_response(text: str):

    fact, model, prediction, unknown = "", "", "", ""

    section = None

    for line in text.split("\n"):

        line = line.strip()

        if line.startswith("FACT:"):
            section = "fact"
            continue

        if line.startswith("MODEL:"):
            section = "model"
            continue

        if line.startswith("PREDICTION:"):
            section = "prediction"
            continue

        if line.startswith("UNKNOWN:"):
            section = "unknown"
            continue

        if section == "fact":
            fact += line + "\n"
        elif section == "model":
            model += line + "\n"
        elif section == "prediction":
            prediction += line + "\n"
        elif section == "unknown":
            unknown += line + "\n"

    return fact.strip(), model.strip(), prediction.strip(), unknown.strip()


# -------------------------
# LATEST REPORT PANEL
# -------------------------
if st.session_state.chat:

    latest_user, latest_bot = st.session_state.chat[-1]

    st.markdown("---")
    st.markdown("## 🚦 Latest City Intelligence Report")

    fact, model, prediction, unknown = parse_response(latest_bot)

    st.markdown("### 📌 FACT")
    st.write(fact)

    st.markdown("### 🧠 MODEL")
    st.write(model)

    st.markdown("### 🔮 PREDICTION")
    st.write(prediction)

    st.markdown("### ⚠️ UNKNOWN")
    st.write(unknown)