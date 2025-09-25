import streamlit as st
import random

# Initialize session state for scores
if 'user_score' not in st.session_state:
    st.session_state.user_score = 0
if 'computer_score' not in st.session_state:
    st.session_state.computer_score = 0

st.title("Rock, Paper, Scissors 🎮")

# User input
user_choice = st.radio("Choose your move:", ["Rock 🪨", "Paper 📄", "Scissors ✂️"])

# Computer choice
computer_choice = random.choice(["Rock 🪨", "Paper 📄", "Scissors ✂️"])

# Game logic
def play_game(user, computer):
    if user == computer:
        return "Tie!"
    elif (user == "Rock 🪨" and computer == "Scissors ✂️") or \
         (user == "Paper 📄" and computer == "Rock 🪨") or \
         (user == "Scissors ✂️" and computer == "Paper 📄"):
        st.session_state.user_score += 1
        return "You win! 🎉"
    else:
        st.session_state.computer_score += 1
        return "Computer wins! 🤖"

# Button to play
if st.button("Play"):
    result = play_game(user_choice, computer_choice)
    st.write(f"Your choice: {user_choice}")
    st.write(f"Computer choice: {computer_choice}")
    st.write(f"Result: {result}")

# Display scores
st.write("---")
st.write(f"**Score:** You: {st.session_state.user_score} | Computer: {st.session_state.computer_score}")

# Reset button
if st.button("Reset Score"):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.experimental_rerun()
