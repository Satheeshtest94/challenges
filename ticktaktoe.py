import streamlit as st
import random

st.set_page_config(page_title="Tic-Tac-Toe ❌⭕", page_icon="🎮", layout="centered")

# --- Initialize session state ---
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
if "current_player" not in st.session_state:
    st.session_state.current_player = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None
if "mode" not in st.session_state:
    st.session_state.mode = "Two Player"  # or "Vs Computer"

# Winning combinations (indexes of board list)
WIN_COMBOS = [(0,1,2),(3,4,5),(6,7,8),  # Rows
              (0,3,6),(1,4,7),(2,5,8),  # Columns
              (0,4,8),(2,4,6)]          # Diagonals

def check_winner(board):
    for (a,b,c) in WIN_COMBOS:
        if board[a] == board[b] == board[c] != "":
            return board[a], (a,b,c)
    if "" not in board:
        return "Draw", None
    return None, None

def make_move(index):
    if st.session_state.board[index] == "" and st.session_state.winner is None:
        st.session_state.board[index] = st.session_state.current_player
        winner, combo = check_winner(st.session_state.board)
        if winner:
            st.session_state.winner = (winner, combo)
        else:
            st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"

def computer_move():
    empty = [i for i, val in enumerate(st.session_state.board) if val == ""]
    if empty and st.session_state.winner is None:
        choice = random.choice(empty)
        make_move(choice)

# --- UI ---
st.title("🎮 Tic-Tac-Toe ❌⭕")

# Mode selection
mode = st.radio("Choose Mode:", ["Two Player", "Vs Computer"], key="mode")

# Game Grid
cols = st.columns(3)
for i in range(3):
    for j in range(3):
        idx = i*3 + j
        highlight = ""
        if st.session_state.winner and st.session_state.winner[1] and idx in st.session_state.winner[1]:
            highlight = "background-color: lightgreen; font-weight: bold; font-size: 22px;"
        with cols[j]:
            if st.button(st.session_state.board[idx] or " ", key=idx, use_container_width=True):
                if st.session_state.winner is None:
                    make_move(idx)
                    # Computer move
                    if st.session_state.mode == "Vs Computer" and st.session_state.current_player == "O":
                        computer_move()

            # Style winning line
            if highlight:
                st.markdown(
                    f"<div style='{highlight} text-align:center'>{st.session_state.board[idx] or ' '}</div>",
                    unsafe_allow_html=True,
                )

# Game Status
if st.session_state.winner:
    if st.session_state.winner[0] == "Draw":
        st.success("It's a Draw! 🤝")
    else:
        st.success(f"🎉 Player {st.session_state.winner[0]} Wins!")
else:
    st.info(f"Turn: Player {st.session_state.current_player}")

# Reset button
if st.button("🔄 Reset Game"):
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.winner = None