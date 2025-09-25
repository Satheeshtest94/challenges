import streamlit as st
import random
import time
import numpy as np

# --- Configuration ---
GRID_SIZE = 15
SPEED = 0.5  # seconds between moves

# --- Initialize Session State ---
def init_game():
    if "snake" not in st.session_state:
        st.session_state.snake = [(7, 7), (7, 6), (7, 5)]  # Starting position
        st.session_state.direction = (0, 1)  # Moving right (row, col)
        st.session_state.food = generate_food()
        st.session_state.score = 0
        st.session_state.game_over = False
        st.session_state.last_update = time.time()
        st.session_state.game_started = False

def generate_food():
    """Generate food at random position not occupied by snake"""
    while True:
        food_pos = (random.randint(0, GRID_SIZE - 1), 
                   random.randint(0, GRID_SIZE - 1))
        if food_pos not in st.session_state.snake:
            return food_pos

def move_snake():
    """Update snake position and check collisions"""
    if st.session_state.game_over:
        return
    
    # Calculate new head position
    head_row, head_col = st.session_state.snake[0]
    new_head = (head_row + st.session_state.direction[0], 
                head_col + st.session_state.direction[1])
    
    # Check wall collisions
    if (new_head[0] < 0 or new_head[0] >= GRID_SIZE or 
        new_head[1] < 0 or new_head[1] >= GRID_SIZE):
        st.session_state.game_over = True
        return
    
    # Check self collision
    if new_head in st.session_state.snake:
        st.session_state.game_over = True
        return
    
    # Add new head
    st.session_state.snake.insert(0, new_head)
    
    # Check food collision
    if new_head == st.session_state.food:
        st.session_state.score += 1
        st.session_state.food = generate_food()
    else:
        # Remove tail if no food eaten
        st.session_state.snake.pop()

def draw_board():
    """Create visual representation of the game board"""
    # Create empty board
    board = np.full((GRID_SIZE, GRID_SIZE), "⬜", dtype=object)
    
    # Place food
    food_row, food_col = st.session_state.food
    board[food_row, food_col] = "🍎"
    
    # Place snake
    for i, (row, col) in enumerate(st.session_state.snake):
        if i == 0:  # Head
            board[row, col] = "🟢"  # Green head
        else:  # Body
            board[row, col] = "🟩"  # Green body
    
    return board

def restart_game():
    """Reset game to initial state"""
    st.session_state.snake = [(7, 7), (7, 6), (7, 5)]
    st.session_state.direction = (0, 1)
    st.session_state.food = generate_food()
    st.session_state.score = 0
    st.session_state.game_over = False
    st.session_state.last_update = time.time()
    st.session_state.game_started = True

def change_direction(new_direction):
    """Change snake direction with collision prevention"""
    current_dir = st.session_state.direction
    
    # Prevent reversing into self
    if (new_direction[0] + current_dir[0] == 0 and 
        new_direction[1] + current_dir[1] == 0):
        return  # Can't reverse
    
    st.session_state.direction = new_direction
    if not st.session_state.game_started:
        st.session_state.game_started = True

# --- Streamlit App ---
st.set_page_config(
    page_title="🐍 Snake Game", 
    page_icon="🐍",
    layout="centered"
)

# Initialize game
init_game()

# Title and styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        font-size: 3em;
        color: #2E8B57;
        margin-bottom: 20px;
    }
    .score-display {
        text-align: center;
        font-size: 2em;
        color: #FF6347;
        margin: 20px 0;
    }
    .direction-display {
        text-align: center;
        font-size: 1.5em;
        color: #4169E1;
        margin: 10px 0;
    }
    .game-board {
        font-family: monospace;
        font-size: 20px;
        line-height: 1.2;
        text-align: center;
        background-color: #f0f0f0;
        padding: 20px;
        border-radius: 10px;
        border: 3px solid #2E8B57;
    }
    .controls {
        text-align: center;
        margin: 20px 0;
    }
    .game-over {
        text-align: center;
        font-size: 2.5em;
        color: #DC143C;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🐍 Snake Game</div>', unsafe_allow_html=True)

# Score and direction display
direction_map = {
    (-1, 0): "UP ↑",
    (1, 0): "DOWN ↓", 
    (0, -1): "LEFT ←",
    (0, 1): "RIGHT →"
}

st.markdown(f'<div class="score-display">Score: {st.session_state.score}</div>', 
            unsafe_allow_html=True)
st.markdown(f'<div class="direction-display">Direction: {direction_map[st.session_state.direction]}</div>', 
            unsafe_allow_html=True)

# Control buttons
st.markdown('<div class="controls">', unsafe_allow_html=True)
col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])

with col2:
    if st.button("↑", key="up", help="Move Up"):
        change_direction((-1, 0))

col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])
with col1:
    if st.button("←", key="left", help="Move Left"):
        change_direction((0, -1))

with col2:
    if st.button("↓", key="down", help="Move Down"):
        change_direction((1, 0))

with col3:
    if st.button("→", key="right", help="Move Right"):
        change_direction((0, 1))

st.markdown('</div>', unsafe_allow_html=True)

# Start/Restart button
if not st.session_state.game_started:
    if st.button("🎮 Start Game", type="primary"):
        st.session_state.game_started = True
        st.rerun()

# Game board display
if not st.session_state.game_over:
    # Auto-update game
    if st.session_state.game_started:
        current_time = time.time()
        if current_time - st.session_state.last_update >= SPEED:
            move_snake()
            st.session_state.last_update = current_time
    
    # Display board
    board = draw_board()
    board_str = ""
    for row in board:
        board_str += "".join(row) + "\n"
    
    st.markdown(f'<div class="game-board"><pre>{board_str}</pre></div>', 
                unsafe_allow_html=True)
    
    # Instructions
    st.markdown("""
    **How to Play:**
    - Use the arrow buttons above to control the snake
    - Eat the 🍎 to grow and increase your score
    - Don't hit the walls or yourself!
    - The snake moves automatically once started
    """)
    
    # Auto-refresh for continuous movement
    if st.session_state.game_started:
        time.sleep(0.1)
        st.rerun()

else:
    # Game Over screen
    st.markdown('<div class="game-over">💀 Game Over!</div>', unsafe_allow_html=True)
    
    # Final board
    board = draw_board()
    board_str = ""
    for row in board:
        board_str += "".join(row) + "\n"
    
    st.markdown(f'<div class="game-board"><pre>{board_str}</pre></div>', 
                unsafe_allow_html=True)
    
    st.markdown(f'<div class="score-display">Final Score: {st.session_state.score}</div>', 
                unsafe_allow_html=True)
    
    # Restart button
    if st.button("🔄 Play Again", type="primary"):
        restart_game()
        st.rerun()
    
    # High score celebration
    if st.session_state.score >= 10:
        st.balloons()
        st.success("🎉 Great job! You scored 10 or more points!")
    elif st.session_state.score >= 5:
        st.success("🎊 Nice work! You're getting good at this!")

# Sidebar with game info
with st.sidebar:
    st.header("🎮 Game Info")
    st.write(f"**Current Score:** {st.session_state.score}")
    st.write(f"**Snake Length:** {len(st.session_state.snake)}")
    st.write(f"**Game Status:** {'Playing' if not st.session_state.game_over else 'Game Over'}")
    
    st.header("🕹️ Controls")
    st.write("- Click arrow buttons to change direction")
    st.write("- Snake moves automatically")
    st.write("- Eat 🍎 to grow")
    st.write("- Avoid walls and yourself")
    
    st.header("⚙️ Settings")
    if st.button("Reset Game"):
        restart_game()
        st.rerun()
    
    # Speed adjustment
    new_speed = st.slider("Game Speed", 0.1, 1.0, SPEED, 0.1)
    if new_speed != SPEED:
        SPEED = new_speed
        st.success(f"Speed updated to {SPEED} seconds per move!")

# Footer
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: gray;">Made with Streamlit 🐍</div>', 
    unsafe_allow_html=True
)