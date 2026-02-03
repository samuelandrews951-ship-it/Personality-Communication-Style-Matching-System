import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Personality & Communication Style Matcher")

st.title("🧠 Personality & Communication Style Matching System")
st.write("Analyze communication preferences and personality style")

st.divider()

# User Inputs
name = st.text_input("Enter your name")

talkative = st.slider("How talkative are you?", 1, 5)
emotional = st.slider("How emotionally expressive are you?", 1, 5)
logical = st.slider("How logical are you in discussions?", 1, 5)
listener = st.slider("How good of a listener are you?", 1, 5)

st.divider()

if st.button("Analyze Personality"):

    # Personality Logic
    if talkative >= 4 and emotional >= 4:
        personality = "Expressive Communicator"
        style = "Emotional & Open"

    elif logical >= 4 and listener >= 4:
        personality = "Thoughtful Listener"
        style = "Calm & Logical"

    elif talkative >= 4 and logical >= 4:
        personality = "Confident Speaker"
        style = "Direct & Clear"

    else:
        personality = "Balanced Personality"
        style = "Adaptive Communication"

    # Score & Grade
    total_score = talkative + emotional + logical + listener
    percentage = (total_score / 20) * 100

    if percentage >= 85:
        grade = "A 🌟 (Excellent)"
    elif percentage >= 70:
        grade = "B 👍 (Very Good)"
    elif percentage >= 55:
        grade = "C 🙂 (Good)"
    else:
        grade = "D ⚠️ (Needs Improvement)"

    # Result Display
    st.success(f"Hello {name} 👋")
    st.subheader("🔍 Your Analysis Result")

    st.write(f"**Personality Type:** {personality}")
    st.write(f"**Communication Style:** {style}")
    st.write(f"**Overall Score:** {total_score} / 20")
    st.write(f"**Grade:** {grade}")

    st.divider()

    # Compatibility Insight
    st.subheader("❤️ Compatibility Insight")

    if personality == "Expressive Communicator":
        st.write("You connect well with empathetic listeners and emotionally intelligent people.")
    elif personality == "Thoughtful Listener":
        st.write("You match well with clear communicators who respect calm discussions.")
    elif personality == "Confident Speaker":
        st.write("You work best with attentive listeners and action-oriented people.")
    else:
        st.write("You adapt easily and communicate well with most personality types.")

    st.divider()

    # Graph Section
    st.subheader("📊 Personality Trait Analysis")

    traits = ["Talkative", "Emotional", "Logical", "Listener"]
    values = [talkative, emotional, logical, listener]

    fig, ax = plt.subplots()
    ax.bar(traits, values)
    ax.set_ylim(0, 5)
    ax.set_ylabel("Score")
    ax.set_title("Personality Trait Scores")

    st.pyplot(fig)

    # Store Data
    data = {
        "Name": [name],
        "Talkative": [talkative],
        "Emotional": [emotional],
        "Logical": [logical],
        "Listener": [listener],
        "Total Score": [total_score],
        "Grade": [grade],
        "Personality": [personality],
        "Style": [style]
    }

    df = pd.DataFrame(data)

    st.divider()
    st.subheader("📄 Recorded Data")
    st.dataframe(df)
