import streamlit as st
import time
from datetime import datetime, timedelta

def format_time(seconds):
    """Format seconds into HH:MM:SS format"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def main():
    st.title("⏱️ Timer App")
    st.markdown("---")
    
    # Initialize session state variables
    if 'start_time' not in st.session_state:
        st.session_state.start_time = None
    if 'elapsed_time' not in st.session_state:
        st.session_state.elapsed_time = 0
    if 'is_running' not in st.session_state:
        st.session_state.is_running = False
    if 'paused_time' not in st.session_state:
        st.session_state.paused_time = 0
    
    # Calculate current elapsed time
    if st.session_state.is_running and st.session_state.start_time:
        current_elapsed = st.session_state.paused_time + (time.time() - st.session_state.start_time)
    else:
        current_elapsed = st.session_state.paused_time
    
    # Display timer
    timer_container = st.container()
    with timer_container:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"<h1 style='text-align: center; font-size: 4rem; color: #1f77b4;'>{format_time(current_elapsed)}</h1>", 
                       unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Control buttons
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col2:
        if st.button("▶️ Start", use_container_width=True, disabled=st.session_state.is_running):
            st.session_state.is_running = True
            st.session_state.start_time = time.time()
            st.rerun()
    
    with col3:
        if st.button("⏸️ Stop", use_container_width=True, disabled=not st.session_state.is_running):
            st.session_state.is_running = False
            if st.session_state.start_time:
                st.session_state.paused_time += (time.time() - st.session_state.start_time)
            st.session_state.start_time = None
            st.rerun()
    
    with col4:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.start_time = None
            st.session_state.elapsed_time = 0
            st.session_state.is_running = False
            st.session_state.paused_time = 0
            st.rerun()
    
    # Status indicator
    st.markdown("---")
    status_col1, status_col2, status_col3 = st.columns(3)
    
    with status_col2:
        if st.session_state.is_running:
            st.success("🟢 Timer is running")
        else:
            st.info("🔴 Timer is stopped")
    
    # Auto-refresh when timer is running
    if st.session_state.is_running:
        time.sleep(0.1)
        st.rerun()
    
    # Additional features
    st.markdown("---")
    st.subheader("📊 Session Info")
    
    if current_elapsed > 0:
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Elapsed Time", format_time(current_elapsed))
        with col2:
            if current_elapsed > 0:
                st.metric("Average per minute", f"{current_elapsed/max(1, current_elapsed//60):.1f}s")
    
    # Instructions
    with st.expander("ℹ️ How to use"):
        st.write("""
        1. **Start**: Click the Start button to begin timing
        2. **Stop**: Click the Stop button to pause the timer (you can resume later)
        3. **Reset**: Click the Reset button to clear the timer and start over
        
        The timer will automatically update while running. You can start and stop multiple times, 
        and the total elapsed time will be preserved until you reset.
        """)

if __name__ == "__main__":
    main()