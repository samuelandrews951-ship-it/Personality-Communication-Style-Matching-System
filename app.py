import streamlit as st
import pandas as pd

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

    # Result Display
    st.success(f"Hello {name} 👋")
    st.subheader("🔍 Your Analysis Result")
    
    st.write(f"**Personality Type:** {personality}")
    st.write(f"**Communication Style:** {style}")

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

    # Store Data
    data = {
        "Name": [name],
        "Talkative": [talkative],
        "Emotional": [emotional],
        "Logical": [logical],
        "Listener": [listener],
        "Personality": [personality],
        "Style": [style]
    }

    df = pd.DataFrame(data)
    st.divider()
    st.subheader("📊 Recorded Data")
    st.dataframe(df)
