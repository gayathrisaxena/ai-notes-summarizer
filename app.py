import streamlit as st

# Title
st.title("🧠 AI Notes Summarizer")

st.write("Paste your notes and get a quick summary ✨")

# Input
notes = st.text_area("Paste your notes here")

# Button
if st.button("Summarize"):

    if notes:

        # Simple summary logic
        sentences = notes.split(".")
        summary = ".".join(sentences[:2])

        st.subheader("📌 Summary")
        st.success(summary)

    else:
        st.warning("Please enter some notes")