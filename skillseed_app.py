import streamlit as st

# App Title
st.set_page_config(page_title="SkillSeed", layout="centered")

# Data
careers = {
    "Doctor": "🩺 Helping people stay healthy",
    "Engineer": "🛠️ Building and fixing things",
    "Teacher": "📚 Teaching and guiding students",
    "Artist": "🎨 Creating art and designs",
    "Entrepreneur": "💡 Starting new ideas and businesses"
}

weekly_tasks = [
    "Draw yourself helping someone",
    "Draw a doctor helping a patient",
    "Draw an engineer building something",
    "Draw a teacher teaching a class",
    "Draw an artist creating art"
]

# Session State
if "page" not in st.session_state:
    st.session_state.page = "dashboard"
if "xp" not in st.session_state:
    st.session_state.xp = 0

# DASHBOARD
if st.session_state.page == "dashboard":
    st.title("🌱 SkillSeed – Grade 1")
    st.subheader("Welcome, Young Explorer!")

    if st.button("Start Career Planning"):
        st.session_state.page = "careers"

# CAREER SELECTION
elif st.session_state.page == "careers":
    st.title("Choose a Career")

    for career, desc in careers.items():
        if st.button(f"{career} {desc}"):
            st.session_state.selected_career = career
            st.session_state.page = "weekly_task"

    if st.button("⬅ Back"):
        st.session_state.page = "dashboard"

# WEEKLY TASK
elif st.session_state.page == "weekly_task":
    st.title(f"{st.session_state.selected_career} Career")

    st.subheader("📅 Weekly Task")
    st.write(weekly_tasks[0])

    if st.button("✅ I Completed This Task"):
        st.session_state.xp += 10
        st.success("Great job! You earned 10 XP ⭐")

    st.info(f"Total XP: {st.session_state.xp}")

    st.subheader("🤖 AI Guide Says:")
    st.write(
        f"You like **{st.session_state.selected_career}**! "
        "This job helps people and needs kindness and curiosity 🌟"
    )


    if st.button("⬅ Back to Careers"):
        st.session_state.page = "careers"
