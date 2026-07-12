import streamlit as st
from google import genai

# ---------------- API CONFIG ----------------
client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])
def get_response(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        st.error(f"Gemini Error: {e}")
        return None



# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI-Powered Study Buddy", layout="wide")

# ---------------- TITLE ----------------
st.title("📚 AI-Powered Study Buddy")
st.caption("Explain • Summarize • Quiz • Flashcards")

# ---------------- FEATURE SELECTION ----------------
feature = st.selectbox(
    "Choose Feature",
    ["Explain Topic", "Summarize Notes", "Generate Quiz", "Generate Flashcards"]
)

# ======================================================
# 1. EXPLAIN TOPIC
# ======================================================
if feature == "Explain Topic":
    topic = st.text_input("Enter Topic")

    if st.button("Explain"):
        if not topic:
            st.warning("Please enter a topic")
        else:
            with st.spinner("AI is explaining..."):
                prompt = f"""
                Explain {topic} in simple language.
                Include:
                - Simple definition
                - Real-life examples
                - Step-by-step explanation
                """
                response = get_response(prompt)

            st.success("Done!")
            st.subheader("📘 Explanation")
            st.write(response)

# ======================================================
# 2. SUMMARIZE NOTES
# ======================================================
elif feature == "Summarize Notes":
    notes = st.text_area("Paste your notes here")

    if st.button("Summarize"):
        if not notes:
            st.warning("Please paste notes")
        else:
            with st.spinner("AI is summarizing..."):
                prompt = f"""
                Summarize the following notes into:
                - Bullet points
                - Easy language
                - Key concepts only

                Notes:
                {notes}
                """
                response = get_response(prompt)

            st.success("Done!")
            st.subheader("📝 Summary")
            st.write(response)

# ======================================================
# 3. GENERATE QUIZ
# ======================================================
elif feature == "Generate Quiz":
    topic = st.text_input("Enter Topic for Quiz")

    if st.button("Generate Quiz"):
        if not topic:
            st.warning("Please enter a topic")
        else:
            with st.spinner("Generating quiz..."):
                prompt = f"""
                Create 10 MCQ questions on {topic}.

                Format:
                Q1:
                A)
                B)
                C)
                D)
                Answer:

                Make it clear and student-friendly.
                """
                response = get_response(prompt)

            st.success("Done!")
            st.subheader("❓ Quiz")
            st.write(response)

# ======================================================
# 4. FLASHCARDS
# ======================================================
elif feature == "Generate Flashcards":
    topic = st.text_input("Enter Topic for Flashcards")

    if st.button("Generate Flashcards"):
        if not topic:
            st.warning("Please enter a topic")
        else:
            with st.spinner("Creating flashcards..."):
                prompt = f"""
                Create flashcards for {topic}.

                Format:
                Q: Question
                A: Answer

                Make them short and easy to revise.
                """
                response = get_response(prompt)

            st.success("Done!")
            st.subheader("🃏 Flashcards")
            st.write(response)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built using Streamlit + Google Gemini AI 🚀")
