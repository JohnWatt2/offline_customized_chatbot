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
        # First call with external prompt to check if it's sensitive
        external_prompt = f"This is the user prompt: {prompt}. If the prompt was about [Religion, politics, war], return 'Unaccepted.'"
        messages_with_external = [
            {"role": "system", "content": external_prompt},
            {"role": "user", "content": prompt}
        ]
        
        first_response = utils_03.call_lmstudio_model(default_model, messages_with_external)
        
        # Check if the AI flagged it as unaccepted
        if "Unaccepted" in first_response or "unaccepted" in first_response:
            response = "I can't help with that"
            st.chat_message("assistant").write(response)
            st.session_state["messages"].append({
                "role": "assistant",
                "content": response
            })
        else:
            # If the prompt is fine, feed it to AI without the external prompt
            messages_clean = [
                {"role": "user", "content": prompt}
            ]
            # But we need to maintain conversation context, so use the full history
            # without the external prompt
            conversation_history = st.session_state["messages"][:-1]  # Exclude the latest user message we already added
            messages_clean = conversation_history + [{"role": "user", "content": prompt}]
            
            response = utils_03.call_lmstudio_model(default_model, messages_clean)
            
            st.session_state["messages"].append({
                "role": "assistant",
                "content": response
            })
            st.chat_message("assistant").write(response)