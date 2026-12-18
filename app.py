
import streamlit as st

st.set_page_config(
    page_title="Scam Shield",
    page_icon="🛡️",
    layout="centered"
)

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #F4F6FA;
    color: #17243A;
}

.main-title {
    color: #17243A;
    text-align: center;
    font-size: 46px;
    font-weight: 800;
}

.subtitle {
    color: #52627A;
    text-align: center;
    font-size: 17px;
}

.section-title {
    color: #17243A;
    font-weight: bold;
}

.stButton > button {
    background-color: #17243A;
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #34465F;
    color: white;
}

.stTextArea textarea {
    background-color: white;
    color: #17243A;
    border: 1px solid #B8C4D6;
    border-radius: 10px;
}

div[data-baseweb="select"] {
    background-color: white;
}

.result-card {
    background-color: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #D8DFE9;
}

.footer {
    text-align: center;
    color: #52627A;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown(
    '<div class="main-title">🛡️ Scam Shield</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI-powered scam detection assistant</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------- INTRODUCTION ----------
st.markdown("## Stay One Step Ahead of Scammers")

st.write(
    "Analyze suspicious SMS messages, emails and WhatsApp "
    "messages to identify possible online fraud."
)

st.divider()


# ---------- LANGUAGE SELECTION ----------
st.markdown("### 🌐 Choose Your Language")

language = st.selectbox(
    "Select your preferred language",
    ["English", "Urdu"]
)


# ---------- MESSAGE INPUT ----------
st.markdown("### 📩 Check a Suspicious Message")

message = st.text_area(
    "Paste your message below",
    placeholder="Paste your suspicious SMS, email or WhatsApp message here...",
    height=180
)

st.caption(
    "Tip: Never share passwords, OTPs or private account information."
)


# ---------- CHECK BUTTON ----------
if st.button("🔍 Check Message", use_container_width=True):

    if message.strip():

        st.session_state["message"] = message

        st.markdown("### 📊 Analysis Result")

        st.markdown("""
        <div class="result-card">
            <h3 style="color:#17243A;">Analysis Pending</h3>
            <p style="color:#52627A;">
                The scam detection engine will be integrated
                in the next development stage.
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.warning("Please enter a message first.")


# ---------- FOOTER ----------
st.write("")
st.divider()

st.markdown(
    '<div class="footer">🛡️ Scam Shield | Stay Alert, Stay Safe</div>',
    unsafe_allow_html=True
)

