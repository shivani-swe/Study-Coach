import streamlit as st

def extract_context(text):
    text=text.lower()

    category="analytical"
    energy="unknown"
    goal="general study"

    if any(word in text for word in ["history", "biology", "memorize", "theory"]):
        category = "memory"
    elif any(word in text for word in ["economics", "concept", "understand"]):
        category = "conceptual"
    elif any(word in text for word in ["design", "creative", "project"]):
        category = "practical"

    # Energy detection
    if any(word in text for word in ["tired", "sleepy", "exhausted"]):
        energy = "low"
    elif any(word in text for word in ["energetic", "excited"]):
        energy = "high"

    # Goal detection
    if "revise" in text:
        goal = "revise"
    elif "assignment" in text:
        goal = "complete assignment"
    elif "practice" in text:
        goal = "practice problems"
    elif "learn" in text:
        goal = "learn new topic"

    return category, energy, goal

def check_missing_info(category,energy,goal):
    questions=[]
    if energy=="unknown":
        questions.append("How is your energy level today? (high/medium/low)")
    if goal=="general study":
        questions.append("What is your main goal? (revise/learn new/assignment/practice)")
    return questions


st.title("Personal Study Coach AI")

user_input=st.text_area(
    "Describe your study situation (time, subject, energy, goals):"
)

if st.button("Generate Study Plan"):
    if user_input:
        st.write("Analyzing your study context")
    else:
        st.warning("Please describe your situation first.")


category, energy, goal = extract_context(user_input)
st.write("Detected cognitive category: ", category)
st.write("Energy level: ", energy)
st.write("Goal: ", goal)