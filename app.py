import streamlit as st

# Website Title
st.set_page_config(page_title="Avadhut Calculator")
st.title("🧮 Avadhut Calculator")

# User Inputs
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)
operation = st.selectbox("Operation", ["Addition", "Subtraction", "Multiplication", "Division"])

# Calculation Logic
if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
    elif operation == "Subtraction":
        result = num1 - num2
    elif operation == "Multiplication":
        result = num1 * num2
    elif operation == "Division":
        result = num1 / num2 if num2 != 0 else "Error: Division by Zero"
    
    st.success(f"Result: {result}")
