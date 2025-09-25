import streamlit as st
import pandas as pd

st.set_page_config(page_title="Event Registration 🎉", layout="centered")

st.title("🎉 Event Registration System")

# Initialize session_state storage
if "registrations" not in st.session_state:
    st.session_state.registrations = []

# Registration form
with st.form("registration_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    event_choice = st.selectbox("Select Event", ["Workshop", "Seminar", "Hackathon", "Networking"])
    submitted = st.form_submit_button("Register ✅")

    if submitted:
        if name and email:
            st.session_state.registrations.append(
                {"Name": name, "Email": email, "Event": event_choice}
            )
            st.success(f"✅ {name}, you have been registered for {event_choice}!")
        else:
            st.error("⚠️ Please fill in all fields.")

# Show live registration count
st.subheader("📊 Live Registration Stats")
total = len(st.session_state.registrations)
st.metric("Total Registrations", total)

# Display registrations as table
if total > 0:
    df = pd.DataFrame(st.session_state.registrations)
    st.dataframe(df, use_container_width=True)

    # CSV export
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "📥 Download Registrations CSV",
        csv,
        "registrations.csv",
        "text/csv",
        key="download-csv",
    )
