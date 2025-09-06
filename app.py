import src.add as add
import src.mult as mult
import src.sub as sub
import src.div as div   
import streamlit as st

st.title("Simple Calculator")


operation = st.selectbox("Choose an operation", ("Addition", "Subtraction", "Multiplication", "Division"))
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")               
if st.button("Calculate"):
    if operation == "Addition":
        result = add.add(num1, num2)
    elif operation == "Subtraction":
        result = sub.add(num1, num2)
    elif operation == "Multiplication":
        result = mult.add(num1, num2)
    elif operation == "Division":
        result = div.div(num1, num2)
    st.success(f"The result is: {result}")

    if operation == "Division" and result == "Division by zero error":
        st.error(result)
