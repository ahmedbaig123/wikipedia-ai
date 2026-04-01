import streamlit as st
from rag import rag_chain

st.set_page_config(page_title="Webpage Article chatbot",page_icon="🤖🌐")
st.title("Ask question about the Article")
query = st.text_input("Enter your question here")

if query:
    with st.spinner("thinking..."):
        answer = rag_chain.invoke(query)

    st.write("##Answer")
    st.write(answer)
