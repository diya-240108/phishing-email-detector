import streamlit as st
import pickle
import re

# Load trained model
model = pickle.load(open("model/phishing_model.pkl", "rb"))

# Load TF-IDF vectorizer
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))


# Detect suspicious URLs
def detect_url(text):

    suspicious_domains = [
        "bit.ly",
        "tinyurl",
        "goo.gl",
        "t.co",
        "rb.gy"
    ]

    for domain in suspicious_domains:

        if domain in text.lower():

            return True

    return False


# Clean text
def clean_text(text):

    text = str(text).lower()

    # Remove URLs
    text = re.sub(r"http\S+", "", text)

    # Remove special characters
    text = re.sub(r"[^a-zA-Z]", " ", text)

    return text


# Streamlit page settings
st.set_page_config(
    page_title="Phishing Email Detection",
    page_icon="🛡️",
    layout="centered"
)

# Title
st.title("🛡️ Phishing Email Detection System")

st.write(
    "This AI model detects whether an email/message is phishing or safe using Machine Learning and URL analysis."
)

# Accuracy info
st.info("Model Accuracy: 95.34%")

# Text input
user_input = st.text_area(
    "Enter Email or Message",
    height=200
)

# Detect button
if st.button("Detect Message"):

    if user_input.strip() == "":

        st.warning("Please enter a message.")

    else:

        # URL detection
        url_flag = detect_url(user_input)

        # Clean input
        cleaned_text = clean_text(user_input)

        # Convert text to vectors
        vector_input = vectorizer.transform([cleaned_text])

        # Predict
        prediction = model.predict(vector_input)[0]

        # Prediction probability
        probability = model.predict_proba(vector_input)[0]

        confidence = max(probability) * 100

        # Final result
        if prediction == 1 or url_flag:

            st.error("⚠️ Phishing/Spam Message Detected")

            st.write(f"Confidence: {confidence:.2f}%")

            if url_flag:
                st.warning("Suspicious shortened URL detected.")

        else:

            st.success("✅ Safe Message")

            st.write(f"Confidence: {confidence:.2f}%")

# Footer
st.markdown("---")

st.caption("Developed using Scikit-learn, TF-IDF, Logistic Regression, and Streamlit")