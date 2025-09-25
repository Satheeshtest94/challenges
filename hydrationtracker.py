import streamlit as st
import datetime
import pandas as pd
import matplotlib.pyplot as plt

# ------------------ Config ------------------ #
st.set_page_config(page_title="💧 Water Intake Tracker", page_icon="💧", layout="centered")

# Initialize session state for daily & weekly intake
if "water_data" not in st.session_state:
    st.session_state.water_data = {}

# ------------------ UI Header ------------------ #
st.title("💧 Water Intake Tracker")
st.write("Track your daily hydration and reach your goals!")

# Goal setup
goal = st.slider("Set your daily goal (Liters):", 1.0, 5.0, 3.0, 0.5)

# Today's date
today = datetime.date.today().strftime("%Y-%m-%d")

# Input section
st.subheader("🚰 Log Your Water Intake")
intake = st.number_input("Enter water intake (in Liters):", min_value=0.0, step=0.1)

if st.button("Add Intake"):
    if today not in st.session_state.water_data:
        st.session_state.water_data[today] = 0.0
    st.session_state.water_data[today] += intake
    st.success(f"Added {intake}L. Keep going! 💪")

# ------------------ Progress Display ------------------ #
st.subheader("📊 Today's Progress")

today_intake = st.session_state.water_data.get(today, 0.0)
progress = min(today_intake / goal, 1.0)

st.progress(progress)
st.info(f"Today's Total: **{today_intake:.2f} L** / {goal:.2f} L")

if today_intake >= goal:
    st.success("🎉 Congrats! You reached your hydration goal today!")

# ------------------ Weekly Chart ------------------ #
st.subheader("📅 Weekly Hydration Chart")

# Build a dataframe from stored data
df = pd.DataFrame(list(st.session_state.water_data.items()), columns=["Date", "Liters"])
df["Date"] = pd.to_datetime(df["Date"])

if not df.empty:
    fig, ax = plt.subplots(figsize=(6,3))
    ax.bar(df["Date"], df["Liters"], color="#4DB6AC")
    ax.axhline(goal, color="red", linestyle="--", label="Goal")
    ax.set_title("Weekly Hydration")
    ax.set_ylabel("Liters")
    ax.legend()
    st.pyplot(fig)
else:
    st.warning("No data yet! Start logging water to see your weekly chart 📈")
