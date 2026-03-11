import streamlit as st
from recommend import recommend_career, get_career_description, get_motivational_quote

st.set_page_config(page_title="AI Career Counseling", page_icon="💼")

st.title("💼 AI-Based Career Counseling System")

# Store answers
if "focus" not in st.session_state:
    st.session_state.focus = "name"

# Function to change focus
def set_focus(field):
    st.session_state.focus = field

# Inputs
name = st.text_input("Enter your name", key="name", on_change=set_focus, args=("age",))
age = st.number_input("Enter your age", min_value=10, max_value=100, key="age", on_change=set_focus, args=("math",))
math = st.number_input("Math score", min_value=0, max_value=100, key="math", on_change=set_focus, args=("science",))
science = st.number_input("Science score", min_value=0, max_value=100, key="science", on_change=set_focus, args=("english",))
english = st.number_input("English score", min_value=0, max_value=100, key="english", on_change=set_focus, args=("interest",))
interest = st.selectbox("Primary Interest", ["technology", "arts", "biology", "design", "commerce", "psychology"], key="interest", on_change=set_focus, args=("secondary_interest",))
secondary_interest = st.selectbox("Secondary Interest (optional)", ["technology", "arts", "biology", "design", "commerce", "psychology"], key="secondary_interest", on_change=set_focus, args=("soft_skill",))
soft_skill = st.selectbox("Strongest Soft Skill", ["communication", "problem-solving", "leadership", "creativity"], key="soft_skill", on_change=set_focus, args=("work_env",))
work_env = st.selectbox("Preferred Work Environment", ["office", "remote", "outdoors", "lab"], key="work_env")

# Recommendation button
if st.button("🚀 Get Career Recommendation"):
    career = recommend_career(math, science, english, interest)
    description = get_career_description(career)
    quote = get_motivational_quote(career)

    st.subheader("Career Counseling Summary")
    st.write(f"**👤 Name:** {name} | **Age:** {age}")
    st.write(f"**📘 Academic Scores:** Math: {math}, Science: {science}, English: {english}")
    st.write(f"**🎯 Primary Interest:** {interest}")
    st.write(f"**➕ Secondary Interest:** {secondary_interest}")
    st.write(f"**🧠 Soft Skill:** {soft_skill}")
    st.write(f"**🏢 Work Preference:** {work_env}")

    st.success(f"💼 Recommended Career: {career}")
    st.info(f"📌 Career Insight: {description}")
    st.write(f"💬 Motivational Quote: _{quote}_")
