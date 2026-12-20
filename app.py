import streamlit as st
from research_assistant.agent import run_agent

st.title("Mera Research Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = []

def show(m):
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        for i, url in enumerate(m["sources"], start=1):
            if f"[{i}]" in m["content"] or f"【{i}】" in m["content"]:
                st.caption(f"[{i}] {url}")

# Purani baatein dikhao
for m in st.session_state.chat:
    show(m)

question = st.chat_input("Apna sawal likhein")

if question:
    history = [{"role": m["role"], "content": m["content"]}
               for m in st.session_state.chat]

    user_msg = {"role": "user", "content": question, "sources": []}
    st.session_state.chat.append(user_msg)
    show(user_msg)

    with st.spinner("Dhoond raha hoon..."):
        answer, sources = run_agent(question, history)

    bot_msg = {"role": "assistant", "content": answer, "sources": sources}
    st.session_state.chat.append(bot_msg)
    show(bot_msg)