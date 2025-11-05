import streamlit as st

st.title("📘 Subject Recommendation Quiz")

questions = [
    "Do you like working with numbers or with words?",
    "Do you enjoy reading or writing stories?",
    "Are you curious about nature and the human body?",
    "Do you prefer logical thinking or creativity?",
    "Which subject do you find easier: Math, Literature, or Biology?"
]

scoreMath = 0
scoreLit = 0
scoreBio = 0

answers = []

st.write("Answer honestly to find out which subject suits you best! 💡")

for q in questions:
    answer = st.text_input(q, key=q)
    answers.append(answer.lower())

if st.button("Get Recommendation"):
    for ans in answers:
        if ans in ["math", "numbers", "logical"]:
            scoreMath += 1
        elif ans in ["literature", "words", "stories", "creativity"]:
            scoreLit += 1
        elif ans in ["biology", "nature", "body"]:
            scoreBio += 1

    if scoreMath > scoreLit and scoreMath > scoreBio:
        st.success("🧮 You should choose **Math!**")
    elif scoreLit > scoreMath and scoreLit > scoreBio:
        st.success("📚 You should choose **Literature!**")
    else:
        st.success("🧬 You should choose **Biology!**")
