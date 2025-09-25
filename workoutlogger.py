import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

# --- Config ---
DATA_FILE = "workout_log.txt"

# --- Helper functions ---
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            lines = f.readlines()
        data = [line.strip().split("|") for line in lines]
        df = pd.DataFrame(data, columns=["Date", "Exercise", "Sets", "Reps", "Weight"])
        df["Date"] = pd.to_datetime(df["Date"])
        df[["Sets", "Reps", "Weight"]] = df[["Sets", "Reps", "Weight"]].astype(float)
        return df
    else:
        return pd.DataFrame(columns=["Date", "Exercise", "Sets", "Reps", "Weight"])


def save_entry(entry):
    with open(DATA_FILE, "a") as f:
        line = "|".join(map(str, entry)) + "\n"
        f.write(line)


# --- Load dataset ---
df = load_data()

# --- Streamlit UI ---
st.title("🏋 Gym Workout Logger (Text File)")

st.sidebar.header("Log New Workout")

# Form for logging workout
with st.sidebar.form("workout_form"):
    log_date = st.date_input("Date", value=datetime.now().date())
    exercise = st.text_input("Exercise name")
    sets = st.number_input("Sets", min_value=1, value=3)
    reps = st.number_input("Reps", min_value=1, value=10)
    weight = st.number_input("Weight (kg)", min_value=0.0, value=20.0, step=2.5)
    submitted = st.form_submit_button("Log Workout")

    if submitted and exercise:
        entry = [log_date, exercise, sets, reps, weight]
        save_entry(entry)
        st.success(f"Logged: {log_date} - {sets}x{reps} {exercise} @ {weight}kg")
        df = load_data()  # Reload data after saving

# --- Display workout history ---
st.subheader("📋 Workout History")
st.dataframe(df)

# --- Weekly progress graph ---
st.subheader("📈 Weekly Progress")

if not df.empty:
    df["Week"] = df["Date"].dt.to_period("W").apply(lambda r: r.start_time)
    df["Total Volume"] = df["Sets"] * df["Reps"] * df["Weight"]
    weekly_progress = df.groupby("Week")["Total Volume"].sum().reset_index()

    fig, ax = plt.subplots()
    ax.plot(weekly_progress["Week"], weekly_progress["Total Volume"], marker="o")
    ax.set_title("Weekly Total Volume (kg lifted)")
    ax.set_xlabel("Week")
    ax.set_ylabel("Total Volume (kg)")
    plt.xticks(rotation=45)

    st.pyplot(fig)
else:
    st.info("No workouts logged yet. Start logging from the sidebar!")