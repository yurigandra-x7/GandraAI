import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
st.set_page_config(page_title="GandraAI", page_icon="🤖")
st.title("🤖 GandraAI")
st.caption("Seu mentor acolhedor, educado e prestativo.")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except FileNotFoundError:
        api_key = None
if not api_key:
    st.error("Configure GROQ_API_KEY no arquivo .env ou nos Secrets do Streamlit.")
    st.stop()

chat = ChatGroq(model="openai/gpt-oss-120b", api_key=api_key)

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

if st.sidebar.button("Nova conversa"):
    st.session_state.mensagens = []
    st.rerun()

for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

if pergunta := st.chat_input("Digite sua mensagem..."):
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Pensando..."):
                mensagens = [SystemMessage(content="Você é um mentor acolhedor, educado e prestativo. Seu nome é GandraAI. Seu objetivo é orientar e ajudar o usuário.")]
                for m in st.session_state.mensagens:
                    mensagens.append(HumanMessage(content=m["content"]) if m["role"] == "user" else AIMessage(content=m["content"]))
                resposta = chat.invoke(mensagens).content
            st.markdown(resposta)
            st.session_state.mensagens.append({"role": "assistant", "content": resposta})
        except Exception:
            st.session_state.mensagens.pop()
            st.error("Não foi possível gerar uma resposta. Verifique a chave API, a conexão e tente novamente.")
