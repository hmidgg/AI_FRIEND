import streamlit as st
from ctransformers import AutoModelForCausalLM

st.set_page_config(page_title="AI Friend", page_icon="🧠")
st.title("🧠 Empathy AI Friend")



def load_llm():
    
    return AutoModelForCausalLM.from_pretrained(
        model_path_or_repo_id="tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf", 
        model_type="llama"
    )
llm=load_llm()

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Talk to me..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    system_prompt = (
        "You are an empathetic, wise, and kind friend. "
        "Analyze the user's feelings and provide short, supportive, and logical advice. "
        "Do not invent stories or characters. Stay focused on the user's input.\n\n"
    )
    
    full_prompt = f"{system_prompt}User: {prompt}\nAssistant:"

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm(full_prompt, max_new_tokens=200, temperature=0.5)
            clean_response = response.split("User:")[0].strip()
            
            st.markdown(clean_response)
            st.session_state.messages.append({"role": "assistant", "content": clean_response})