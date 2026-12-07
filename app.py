import streamlit as st
import pickle

# Load your saved brain
with open('spam_detector.pkl', 'rb') as f:
    model = pickle.load(f)

with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

st.title("📩 Spam Detector")
st.write("Type any message and I will tell you if it's spam or ham!")

message = st.text_area("Your message:", height=100)

if st.button("Check"):
    if message.strip() == "":
        st.warning("Please type a message first!")
    else:
        msg_tfidf = vectorizer.transform([message])
        result = model.predict(msg_tfidf)
        if result[0] == 1:
            st.error("🚫 SPAM! This looks like spam.")
        else:
            st.success("✅ HAM - Normal message. Safe!")