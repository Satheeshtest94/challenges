
import streamlit as st

st.set_page_config(page_title="Workshop Registration", page_icon="📝", layout="centered")

st.title("📝 Social eagle Workshop Registration Form")

# --- Create Form ---
with st.form("user_form", clear_on_submit=True):
    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    phone = st.text_input("Phone Number")
    age = st.number_input("Age", min_value=10, max_value=100, step=1)
    gender = st.radio("Gender", ["Male", "Female", "Other"])
    experience = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])
    motivation = st.text_area("Why do you want to attend this workshop?")

    submitted = st.form_submit_button("Register")

# --- Form Submission Logic ---
if submitted:
    if not name or not email or not phone:
        st.error("⚠️ Please fill in all required fields!")
    else:
        st.success(f"✅ Thank you, {name}! Your registration has been recorded.")
        st.write("### 📌 Details Submitted:")
        st.write(f"- **Name:** {name}")
        st.write(f"- **Email:** {email}")
        st.write(f"- **Phone:** {phone}")
        st.write(f"- **Age:** {age}")
        st.write(f"- **Gender:** {gender}")
        st.write(f"- **Experience Level:** {experience}")
        st.write(f"- **Motivation:** {motivation}")
