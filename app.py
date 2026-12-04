import streamlit as st
from main import chat_bot
from langchain_core.messages import HumanMessage

CONFIG = {
    "configurable": {
        "thread_id": "thread_1"
    }
}

st.title("Chat with LangGraph")

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# Display conversation history
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("You:")

if user_input:

    # Display user message
    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in chat_bot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,  # Correct spelling
                stream_mode="messages"
            )
            if message_chunk.content
        )

    # Save AI response
    st.session_state["message_history"].append({
        "role": "assistant",  # Not user
        "content": ai_message
    })

