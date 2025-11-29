import streamlit as st

# App title
st.title("Simple Calculator")

# Numeric inputs
num1 = st.number_input("Enter first number:", value=0.0)
num2 = st.number_input("Enter second number:", value=0.0)

# Dropdown for operation
operation = st.selectbox("Choose operation:", ["+", "-", "*", "/"])

# Button to compute
if st.button("Calculate"):
    try:
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                st.error("Division by zero is not allowed.")
                result = None

        if result is not None:
            st.success(f"Result: {num1} {operation} {num2} = {result}")
    except Exception as e:
        st.error(f"Error: {e}")