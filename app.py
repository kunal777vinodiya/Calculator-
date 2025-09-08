from src.add import add
from src.mult import mult
from src.sub import sub
from src.div import div   
import streamlit as st

st.title("Simple Calculator")


operation = st.selectbox("Choose an operation", ("Addition", "Subtraction", "Multiplication", "Division"))
a = st.number_input("Enter first number")
b = st.number_input("Enter second number")               
if st.button("Calculate"):
    if operation == "Addition":
        result = add(a, b)
    if operation == "Subtraction":
        result = sub(a, b)
    if operation == "Multiplication":
        result = mult(a, b)
    if operation == "Division":
        result = div(a, b)
    

    st.write(f"Result : {result}", )
st.feedback("stars")