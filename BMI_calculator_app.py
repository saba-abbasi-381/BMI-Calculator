import streamlit as st
from BMI_calculator import BMI_calculator

st.title("BMI Calculator")

weight = st.number_input("enter your weight in Kg: ", min_value=0.0)
height = st.number_input("enter your height in feet: ",min_value = 0.0)

if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        result = BMI_calculator(height, weight)
        st.success(result)
    else:
        st.warning("Height and weight must be greater than 0")
