import streamlit as st
from src.generator import generate_quiz

st.set_page_config(
    page_title="AI Sports Quiz",
    page_icon="🏆",
    layout="wide"
)

st.title("🏆 AI Sports Quiz Generator")

# ------------------------
# Session State
# ------------------------

if "quiz" not in st.session_state:
    st.session_state.quiz = []

# ------------------------
# Sidebar
# ------------------------

sport = st.selectbox(
    "Select Sport",
    [
        "Cricket",
        "Football",
        "Badminton",
        "Basketball",
        "Tennis"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)

col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Quiz", use_container_width=True):

        with st.spinner("Generating Quiz..."):

            st.session_state.quiz = generate_quiz(
                sport,
                difficulty
            )

with col2:
    if st.button("Regenerate Quiz", use_container_width=True):

        with st.spinner("Generating New Quiz..."):

            st.session_state.quiz = generate_quiz(
                sport,
                difficulty
            )

# ------------------------
# Display Quiz
# ------------------------

if st.session_state.quiz:

    st.divider()

    st.header("Quiz")

    for i, q in enumerate(st.session_state.quiz):

        st.subheader(f"Question {i+1}")

        st.write(q["question"])

        answer = st.radio(
            "Choose one option",
            [
                "A",
                "B",
                "C",
                "D"
            ],
            format_func=lambda x: f"{x}. {q['options'][x]}",
            key=f"radio_{i}"
        )

        if st.button(
            "View Answer",
            key=f"button_{i}"
        ):

            if answer == q["correct_answer"]:

                st.success("✅ Correct Answer!")

            else:

                st.error("❌ Wrong Answer")

            st.info(
                f"Correct Answer: "
                f"{q['correct_answer']}. "
                f"{q['options'][q['correct_answer']]}"
            )

            st.write(
                f"**Explanation:** {q['explanation']}"
            )

        st.divider()