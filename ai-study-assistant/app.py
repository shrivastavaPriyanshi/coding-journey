import streamlit as st

import utils.transport
import utils.session
st.title("AI Study Assistant")

st.write("Welcome to my AI-powered study app!")

question = st.text_input("Enter your study question:")

if st.button("Ask AI"):
    st.write("You clicked the button!")
    st.write("Your question is:", question)