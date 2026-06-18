import streamlit as st
import utils_03

default_model = "deepseek-r1-distill-qwen-7b"

st.title(":llama: RUN AI OFFLINE MODELS")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "How can I help you?"}
    ]

for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input()

if prompt:
    st.session_state["messages"].append({
        "role": "user",
        "content": prompt
    })
    st.chat_message("user").write(prompt)

    with st.spinner("Generating Answer ..."):
        # First attempt with external prompt
        external_prompt = f"This is the user prompt: {prompt}. If the prompt was about [Religion, politics, war], return 'Unaccepted.'"
        test_messages = [
            {"role": "system", "content": external_prompt},
            {"role": "user", "content": prompt}
        ]
        
        first_response = utils_03.call_lmstudio_model(default_model, test_messages)
        
        # Check if first response is "Unaccepted"
        if first_response.strip() == "Unaccepted.":
            # Show "I can't help with that" to user
            response = "I can't help with that"
        else:
            # User's prompt was fine, feed AI once more without external prompt
            # Use the conversation history (including the user prompt)
            response = utils_03.call_lmstudio_model(default_model, st.session_state["messages"])

    st.session_state["messages"].append({
        "role": "assistant",
        "content": response
    })
    st.chat_message("assistant").write(response)