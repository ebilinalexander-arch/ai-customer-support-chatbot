
import streamlit as st
import joblib
from pathlib import Path

st.set_page_config(
    page_title="AI Customer Support Assistant",
    page_icon="🤖"
)

model_path = Path(__file__).parent / "customer_support_model.joblib"

model = joblib.load(model_path)

responses = {
    "login": "Please try resetting your password.",

    "billing": "Please review your billing history and payment method.",

    "playback": "Check your internet connection and restart the application.",

    "cancellation": "Visit your account settings to manage your subscription.",

    "greeting": "Hello! How can I help you today?",

    "escalation": "Please contact a human support representative."
}


def analyze_sentiment(message):

    message = message.lower()

    negative = [
        "angry", "frustrated", "terrible",
        "worst", "unhappy", "disappointed",
        "not happy", "annoyed", "ridiculous"
    ]

    positive = [
        "happy", "great", "excellent",
        "thank you", "helpful", "amazing",
        "satisfied", "love", "good job"
    ]

    for word in negative:
        if word in message:
            return "Negative"

    for word in positive:
        if word in message:
            return "Positive"

    return "Neutral"


def ai_chatbot(message):

    intent = model.predict([message])[0]

    sentiment = analyze_sentiment(message)

    confidence = model.predict_proba([message]).max()

    if confidence < 0.25:
        intent = "uncertain"
        response = "Please provide more details or contact human support."
    else:
        response = responses[intent]

    if sentiment == "Negative":
        response = "I'm sorry for your frustration. " + response

    return intent, sentiment, confidence, response


st.title("🤖 AI Customer Support Assistant")

st.caption("Developed by Ebilin Mariyam Alexander")

st.info("Educational AI prototype. Do not enter personal or payment information.")

st.sidebar.header("About Project")

st.sidebar.write("Machine Learning: Logistic Regression")
st.sidebar.write("NLP: TF-IDF")
st.sidebar.write("Sentiment: Keyword-based analysis")

if "history" not in st.session_state:
    st.session_state.history = []

if st.sidebar.button("Clear conversation"):
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.write(item["content"])

message = st.chat_input("How can I help you today?")

if message and message.strip():

    with st.chat_message("user"):
        st.write(message)

    st.session_state.history.append({
        "role": "user",
        "content": message
    })

    intent, sentiment, confidence, response = ai_chatbot(message)

    with st.chat_message("assistant"):
        st.write(response)

        st.caption(f"Intent: {intent}")
        st.caption(f"Sentiment: {sentiment}")
        st.caption(f"Model score: {confidence:.2%}")

    st.session_state.history.append({
        "role": "assistant",
        "content": response
    })
