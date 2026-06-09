
import streamlit as st
from chatbot import get_answer 

st.title("College FAQ Chatbot")

question= st.text_input("ask a question")

if st.button("submit"):
    answer = get_answer(question)

    st.write("answer:")
    st.success(answer)