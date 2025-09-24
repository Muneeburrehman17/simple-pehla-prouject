import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(page_title="Mera Streamlit App", page_icon="🚀")

# Title
st.title("🚀 Mera Pehla Streamlit App")

# Sidebar
st.sidebar.header("Options")
option = st.sidebar.selectbox("Kya karna hai?", ["Home", "Data Analysis", "Calculator"])

if option == "Home":
    st.write("## Khush Aamdeed!")
    st.write("Yeh ek simple Streamlit app hai.")
    
    name = st.text_input("Apna naam likhen:")
    if name:
        st.write(f"Salam {name}! 👋")

elif option == "Data Analysis":
    st.write("## Data Analysis")
    
    # Sample data
    data = pd.DataFrame({
        'x': np.random.randn(100),
        'y': np.random.randn(100)
    })
    
    st.write("### Sample Data")
    st.dataframe(data.head())
    
    st.write("### Chart")
    st.line_chart(data)

elif option == "Calculator":
    st.write("## Simple Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        num1 = st.number_input("Pehla number:", value=0.0)
    
    with col2:
        num2 = st.number_input("Dusra number:", value=0.0)
    
    operation = st.selectbox("Operation:", ["+", "-", "*", "/"])
    
    if st.button("Calculate"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            result = num1 / num2 if num2 != 0 else "Error: Division by zero"
        
        st.success(f"Result: {result}")