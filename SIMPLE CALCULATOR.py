import streamlit as st

st.markdown("<h1 style='color: #4CAF50;'>WELCOME TO CALCULATOR!</h1>", unsafe_allow_html=True)

operation = st.selectbox("Choose an operation", ["+", "-", "*", "/"])

a = st.number_input("Enter first number:", value=0, step=1)
b = st.number_input("Enter second number:", value=0, step=1)

if operation in ["+", "-"]:
    c = st.number_input("Enter third number:", value=0, step=1)
    d = st.number_input("Enter fourth number:", value=0, step=1)

if st.button("Calculate"):
    if operation == "+":
        st.success(f"Result: {a + b + c + d}")
    elif operation == "-":
        st.success(f"Result: {a - b - c - d}")
    elif operation == "*":
        st.success(f"Result: {a * b}")
    elif operation == "/":
        if b == 0:
            st.error("ERROR")
        else:
            st.success(f"Result: {a / b}")

    
