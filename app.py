import streamlit as st
from chatbot import get_answer

st.set_page_config(
    page_title="Farheen's AI FAQ Chatbot",
    page_icon="",
    layout="centered"
)

st.title("Farheen's Context-Aware Intelligent FAQ Chatbot")
st.write("Ask any question from the FAQ database.")

user_question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if user_question.strip():
        answer = get_answer(user_question)

        st.success("Answer")
        st.write(answer)
    else:
        st.warning("Please enter a question.")