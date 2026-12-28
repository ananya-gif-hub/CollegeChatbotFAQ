import streamlit as st
from chatbot import get_answer, get_questions

st.set_page_config(page_title="College FAQ Chatbot", page_icon="🎓")
st.title("College FAQ Chatbot")
st.caption("Portfolio demo using a fictional college FAQ dataset. Not official university information.")

mode = st.radio("How would you like to ask?", ["Choose a sample question", "Type a question"], horizontal=True)
with st.form("faq_form"):
    if mode == "Choose a sample question":
        question = st.selectbox("Sample questions", get_questions())
    else:
        question = st.text_input("Ask a question", placeholder="e.g. Where is the library?")
    submitted = st.form_submit_button("Get answer")

if submitted:
    st.write("Answer:")
    st.info(get_answer(question))
