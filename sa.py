import streamlit as st
import pandas as pd
import os

# --- Fixed credentials ---
FIXED_USERNAME = "SraAyu"
FIXED_PASSWORD = "24022908"
DATA_FILE = "grievances.csv"

# --- Initialize session state ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'history_access' not in st.session_state:
    st.session_state.history_access = False
if 'current_slide' not in st.session_state:
    st.session_state.current_slide = "Login"
if 'conversation' not in st.session_state:
    st.session_state.conversation = {}

# --- CSS for dark pink + green theme ---
st.markdown("""
<style>
body { background-color: #8B008B; color: #00FF00; }
.css-1d391kg { background-color: #4B0082 !important; padding: 2rem; border-radius: 15px; color: #00FF00; }
.stButton>button { background-color: #FF1493; color: #00FF00; font-weight: bold; }
input, textarea, select, .stSlider>div>div { background-color: #2E0854 !important; color: #00FF00 !important; }
</style>
""", unsafe_allow_html=True)

# --- Helper function to move slides ---
def go_to_slide(slide_name):
    st.session_state.current_slide = slide_name

# --- Slide 1: Login ---
if st.session_state.current_slide == "Login":
    st.title("SraAyu's Secret Desire Portal 💗")
    st.subheader("Enter your forbidden username to unlock the magic…")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == FIXED_USERNAME and password == FIXED_PASSWORD:
            st.session_state.logged_in = True
            st.success(f"Welcome, {username}! Your secrets are safe with me 😘")
            go_to_slide("Grievance Form")
        else:
            st.error("❌ Naughty credentials, try again 😏")

# --- Slide 2: Grievance Form ---
elif st.session_state.current_slide == "Grievance Form":
    if not st.session_state.logged_in:
        st.warning("You must log in first…")
        st.stop()
    st.title("Whisper Your Secret 💌")
    st.subheader("Tell me what's bothering your heart… or body 😏")
    grievance_title = st.text_input("Title of Desire / Complaint")
    grievance_text = st.text_area("Confess your deepest thoughts…")
    mood = st.selectbox("Mood", ["😡 Angry", "😢 Sad", "😐 Neutral", "😊 Happy", "😏 Naughty"])
    severity = st.slider("Intensity of Feeling 🔥", 1, 10, 5)
    
    if st.button("Submit Secret"):
        if not grievance_title or not grievance_text:
            st.error("I need both a title and your naughty confession 😘")
        else:
            st.session_state.conversation['grievance'] = {
                "Title": grievance_title,
                "Text": grievance_text,
                "Mood": mood,
                "Severity": severity
            }
            go_to_slide("Blocked Question")

# --- Slide 3: Blocked Question (only optional her reply) ---
elif st.session_state.current_slide == "Blocked Question":
    st.title("💔 Why did you block me?")
    st.write("Optional: She can leave her reply empty 😏")
    
    her_reply = st.text_area("Her Reply (optional)")
    
    if st.button("Next"):
        st.session_state.conversation['blocked_question'] = {
            "her_reply": her_reply if her_reply else ""
        }
        # Save to CSV
        grievance = st.session_state.conversation['grievance']
        blocked = st.session_state.conversation['blocked_question']
        new_data = pd.DataFrame([{
            "Title": grievance['Title'],
            "Text": grievance['Text'],
            "Mood": grievance['Mood'],
            "Severity": grievance['Severity'],
            "Her_Reply": blocked['her_reply']
        }])
        if os.path.exists(DATA_FILE):
            old_data = pd.read_csv(DATA_FILE)
            updated_data = pd.concat([old_data, new_data], ignore_index=True)
        else:
            updated_data = new_data
        updated_data.to_csv(DATA_FILE, index=False)
        go_to_slide("Confirmation")

# --- Slide 4: Confirmation ---
elif st.session_state.current_slide == "Confirmation":
    st.title("💖 Thank You, My Beloved 💖")
    st.write("Your intimate conversation has been safely delivered 💌")
    
    if st.button("Go to History"):
        go_to_slide("History")

# --- Slide 5: History (password protected) ---
elif st.session_state.current_slide == "History":
    st.title("Your Romantic Archive 📖")
    if not st.session_state.history_access:
        pwd = st.text_input("Enter password to view History 🔒", type="password")
        if st.button("Unlock Secrets"):
            if pwd == FIXED_PASSWORD:
                st.session_state.history_access = True
                st.success("Secrets unlocked! 💖")
            else:
                st.error("Wrong password… 😏")
                st.stop()
    if st.session_state.history_access:
        if os.path.exists(DATA_FILE):
            history = pd.read_csv(DATA_FILE)
            st.dataframe(history)
            st.write("See all replies (Her Reply) 😘")
        else:
            st.info("No confessions yet… the anticipation is thrilling 😏")

# --- Slide 6: About ---
elif st.session_state.current_slide == "About":
    st.title("About This Passionate Portal 💗")
    st.write("A playful, secret space where your heart can speak… and maybe tease 😘")
    st.write("Submit your whispers, track them, and let your soul be naughty, playful, and romantic.")