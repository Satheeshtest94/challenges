import streamlit as st

# BMI Calculator App
st.title("🏋 BMI Calculator")

# User inputs
height = st.number_input("Enter your height (cm):", min_value=50.0, max_value=250.0, step=0.1)
weight = st.number_input("Enter your weight (kg):", min_value=10.0, max_value=300.0, step=0.1)

if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        # BMI Formula
        bmi = weight / ((height / 100) ** 2)

        # Determine category
        if bmi < 18.5:
            category = "Underweight 🟡"
        elif 18.5 <= bmi < 25:
            category = "Normal ✅"
        elif 25 <= bmi < 30:
            category = "Overweight 🟠"
        else:
            category = "Obese 🔴"

        st.success(f"Your BMI is **{bmi:.2f}**")
        st.info(f"Category: {category}")
    else:
        st.warning("Please enter valid height and weight.")
