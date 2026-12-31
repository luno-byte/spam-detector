import joblib
import streamlit as st

@st.cache_resource
def load_model():
    return joblib.load("spam_model.joblib")

model = load_model()

st.title("Scam Message Detector")
msg = st.text_area("Paste an SMS message", max_chars=1000)

if st.button("Check"):
    if not msg.strip():
        st.warning("Please enter a message.")
    elif model.predict([msg])[0] == "spam":
        st.error("This looks like spam.")
    else:
        st.success("This looks genuine.")
    st.caption("This model can be wrong. Never share an OTP or pay to get a job.")
