import streamlit as st

st.set_page_config(
    page_title="Scam Shield",
    page_icon="🛡️",
    layout="centered",
)

# ---------- TEXT (English / Urdu) ----------
TEXT = {
    "English": {
        "title": "🛡️ Scam Shield",
        "subtitle": "Your AI-powered scam detection assistant",
        "intro_title": "Stay One Step Ahead of Scammers",
        "intro": "Analyze suspicious SMS, email and WhatsApp messages to spot possible online fraud.",
        "lang_label": "🌐 Language",
        "input_title": "📩 Check a Suspicious Message",
        "input_label": "Paste your message below",
        "placeholder": "Paste your suspicious SMS, email or WhatsApp message here...",
        "chars": "characters",
        "check": "🔍 Check Message",
        "clear": "🗑️ Clear",
        "example": "✨ Try an example",
        "example_text": (
            "URGENT: Your bank account will be blocked today. "
            "Click http://secure-bank-verify.example and share your OTP to avoid suspension."
        ),
        "result_title": "📊 Analysis Result",
        "result_empty_title": "No result yet",
        "result_empty": "Paste a message and press “Check Message”. Your result will appear here.",
        "result_pending_title": "Analysis Pending",
        "result_pending": "The scam detection engine will be integrated in the next development stage.",
        "warn_empty": "Please enter a message first.",
        "tips_title": "Quick safety tips",
        "tips": [
            ("🔐", "Never share OTPs", "Banks and apps never ask for your OTP or PIN."),
            ("🔗", "Don't trust urgent links", "Scammers create panic to make you click fast."),
            ("📞", "Verify directly", "Call the official helpline, not the number in the message."),
        ],
        "privacy": "🔒 Don't paste passwords or card numbers. Only paste the suspicious message.",
        "footer": "🛡️ Scam Shield | Stay Alert, Stay Safe",
    },
    "Urdu": {
        "title": "🛡️ اسکیم شیلڈ",
        "subtitle": "آپ کا اے آئی پر مبنی دھوکہ دہی کی نشاندہی کا معاون",
        "intro_title": "دھوکہ بازوں سے ایک قدم آگے رہیں",
        "intro": "مشکوک ایس ایم ایس، ای میل اور واٹس ایپ پیغامات چیک کریں تاکہ آن لائن فراڈ کی نشاندہی ہو سکے۔",
        "lang_label": "🌐 زبان",
        "input_title": "📩 مشکوک پیغام چیک کریں",
        "input_label": "اپنا پیغام یہاں پیسٹ کریں",
        "placeholder": "اپنا مشکوک ایس ایم ایس، ای میل یا واٹس ایپ پیغام یہاں پیسٹ کریں...",
        "chars": "حروف",
        "check": "🔍 پیغام چیک کریں",
        "clear": "🗑️ صاف کریں",
        "example": "✨ مثال آزمائیں",
        "example_text": (
            "فوری اطلاع: آپ کا بینک اکاؤنٹ آج بلاک ہو جائے گا۔ "
            "بندش سے بچنے کے لیے http://secure-bank-verify.example پر کلک کریں اور اپنا OTP بھیجیں۔"
        ),
        "result_title": "📊 تجزیے کا نتیجہ",
        "result_empty_title": "ابھی کوئی نتیجہ نہیں",
        "result_empty": "پیغام پیسٹ کریں اور “پیغام چیک کریں” دبائیں۔ نتیجہ یہاں ظاہر ہوگا۔",
        "result_pending_title": "تجزیہ زیرِ التوا",
        "result_pending": "فراڈ کی نشاندہی کا نظام اگلے مرحلے میں شامل کیا جائے گا۔",
        "warn_empty": "براہِ کرم پہلے کوئی پیغام درج کریں۔",
        "tips_title": "حفاظتی مشورے",
        "tips": [
            ("🔐", "OTP کبھی شیئر نہ کریں", "بینک اور ایپس کبھی آپ سے OTP یا PIN نہیں مانگتے۔"),
            ("🔗", "جلدی والے لنکس پر بھروسہ نہ کریں", "فراڈ کرنے والے گھبراہٹ پیدا کر کے کلک کرواتے ہیں۔"),
            ("📞", "خود تصدیق کریں", "پیغام والے نمبر کے بجائے سرکاری ہیلپ لائن پر کال کریں۔"),
        ],
        "privacy": "🔒 پاس ورڈ یا کارڈ نمبر پیسٹ نہ کریں۔ صرف مشکوک پیغام پیسٹ کریں۔",
        "footer": "🛡️ اسکیم شیلڈ | چوکس رہیں، محفوظ رہیں",
    },
}

# ---------- SESSION STATE ----------
st.session_state.setdefault("message", "")
st.session_state.setdefault("result_state", "empty")  # empty | pending


def load_example():
    lang_now = st.session_state.get("lang", "English")
    st.session_state["message"] = TEXT[lang_now]["example_text"]
    st.session_state["result_state"] = "empty"


def clear_message():
    st.session_state["message"] = ""
    st.session_state["result_state"] = "empty"


# ---------- LANGUAGE (top, so the whole page can translate) ----------
lang = st.session_state.get("lang", "English")
t = TEXT[lang]
is_rtl = lang == "Urdu"
direction = "rtl" if is_rtl else "ltr"
align = "right" if is_rtl else "left"

# ---------- CUSTOM DESIGN ----------
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&display=swap');

#MainMenu, footer, header {{ visibility: hidden; }}

.stApp {{
    background: linear-gradient(180deg, #E3F3F0 0%, #F4F8FC 100%);
    color: #0B2A4A;
}}

.block-container {{
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

.rtl-block {{
    direction: {direction};
    text-align: {align};
    {"font-family: 'Noto Nastaliq Urdu', serif; line-height: 2.1;" if is_rtl else ""}
}}

.hero {{
    background: linear-gradient(135deg, #0B2A4A 0%, #0F4C5C 100%);
    border-radius: 18px;
    padding: 30px 20px 26px 20px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 8px 24px rgba(23, 36, 58, 0.18);
}}
.main-title {{
    color: #FFFFFF;
    font-size: 44px;
    font-weight: 800;
    margin: 0;
    {"font-family: 'Noto Nastaliq Urdu', serif; line-height: 1.9;" if is_rtl else ""}
}}
.subtitle {{
    color: #BFE9E3;
    font-size: 17px;
    margin-top: 6px;
    {"font-family: 'Noto Nastaliq Urdu', serif; line-height: 2;" if is_rtl else ""}
}}

.intro-title {{
    color: #0B2A4A;
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 4px;
}}
.intro-text {{
    color: #52627A;
    font-size: 16px;
}}

.section-title {{
    color: #0B2A4A;
    font-size: 20px;
    font-weight: 700;
    margin: 6px 0;
}}

/* Buttons */
.stButton > button {{
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    border: 1px solid #0B2A4A;
    transition: all 0.15s ease;
}}
.stButton > button[kind="primary"],
.stButton > button[data-testid="stBaseButton-primary"] {{
    background-color: #0B2A4A;
    color: #FFFFFF;
}}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="stBaseButton-primary"]:hover {{
    background-color: #0D9488;
    border-color: #0D9488;
    color: #FFFFFF;
}}
.stButton > button[kind="secondary"],
.stButton > button[data-testid="stBaseButton-secondary"] {{
    background-color: #FFFFFF;
    color: #0B2A4A;
}}
.stButton > button[kind="secondary"]:hover,
.stButton > button[data-testid="stBaseButton-secondary"]:hover {{
    border-color: #0D9488;
    color: #0D9488;
}}

/* Inputs */
.stTextArea textarea {{
    background-color: #FFFFFF;
    color: #0B2A4A;
    border: 1px solid #B8C4D6;
    border-radius: 12px;
    direction: {direction};
    text-align: {align};
    {"font-family: 'Noto Nastaliq Urdu', serif; line-height: 2.2;" if is_rtl else ""}
}}
.stTextArea textarea:focus {{
    border-color: #0D9488;
    box-shadow: 0 0 0 2px rgba(13, 148, 136, 0.20);
}}
div[data-baseweb="select"] > div {{
    background-color: #FFFFFF;
    border-radius: 10px;
}}

/* Result card */
.result-card {{
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #D3E4E8;
    border-left: 6px solid #5EC4B8;
    box-shadow: 0 2px 10px rgba(23, 36, 58, 0.05);
    direction: {direction};
    text-align: {align};
    {"font-family: 'Noto Nastaliq Urdu', serif;" if is_rtl else ""}
}}
.result-card.pending {{ border-left-color: #0D9488; }}
.result-card h3 {{ color: #0B2A4A; margin: 0 0 6px 0; }}
.result-card p  {{ color: #52627A; margin: 0; {"line-height: 2;" if is_rtl else ""} }}

/* Tip cards */
.tip-card {{
    background: #FFFFFF;
    border: 1px solid #D3E4E8;
    border-top: 4px solid #0D9488;
    border-radius: 14px;
    padding: 16px;
    height: 100%;
    direction: {direction};
    text-align: {align};
    {"font-family: 'Noto Nastaliq Urdu', serif;" if is_rtl else ""}
}}
.tip-icon  {{ font-size: 26px; }}
.tip-title {{ color: #0B2A4A; font-weight: 700; margin: 6px 0 4px 0; font-size: 15px; }}
.tip-text  {{ color: #52627A; font-size: 13px; {"line-height: 2;" if is_rtl else ""} }}

.privacy-note {{
    background: #FFF8E6;
    border: 1px solid #F3DFA2;
    color: #6B5300;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 14px;
    direction: {direction};
    text-align: {align};
    {"font-family: 'Noto Nastaliq Urdu', serif; line-height: 2;" if is_rtl else ""}
}}

.footer {{
    text-align: center;
    color: #52627A;
    font-size: 13px;
}}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- HEADER ----------
st.markdown(
    f"""
<div class="hero">
    <div class="main-title">{t['title']}</div>
    <div class="subtitle">{t['subtitle']}</div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------- LANGUAGE SELECTION ----------
st.selectbox(
    t["lang_label"],
    ["English", "Urdu"],
    key="lang",
    format_func=lambda x: "English" if x == "English" else "اردو (Urdu)",
)

# ---------- INTRODUCTION ----------
st.markdown(
    f"""
<div class="rtl-block">
    <div class="intro-title">{t['intro_title']}</div>
    <div class="intro-text">{t['intro']}</div>
</div>
""",
    unsafe_allow_html=True,
)

st.divider()

# ---------- MESSAGE INPUT ----------
st.markdown(
    f'<div class="section-title rtl-block">{t["input_title"]}</div>',
    unsafe_allow_html=True,
)

st.button(t["example"], on_click=load_example)

message = st.text_area(
    t["input_label"],
    key="message",
    placeholder=t["placeholder"],
    height=180,
)

st.caption(f"{len(message)} {t['chars']}")

st.markdown(
    f'<div class="privacy-note">{t["privacy"]}</div>',
    unsafe_allow_html=True,
)

st.write("")

# ---------- ACTION BUTTONS ----------
col_check, col_clear = st.columns([3, 1])

with col_check:
    check_clicked = st.button(t["check"], type="primary", use_container_width=True)

with col_clear:
    st.button(t["clear"], on_click=clear_message, use_container_width=True)

if check_clicked:
    if message.strip():
        st.session_state["result_state"] = "pending"
    else:
        st.session_state["result_state"] = "empty"
        st.warning(t["warn_empty"])

# ---------- RESULT AREA (always visible) ----------
st.write("")
st.markdown(
    f'<div class="section-title rtl-block">{t["result_title"]}</div>',
    unsafe_allow_html=True,
)

if st.session_state["result_state"] == "pending":
    st.markdown(
        f"""
<div class="result-card pending">
    <h3>{t['result_pending_title']}</h3>
    <p>{t['result_pending']}</p>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        f"""
<div class="result-card">
    <h3>{t['result_empty_title']}</h3>
    <p>{t['result_empty']}</p>
</div>
""",
        unsafe_allow_html=True,
    )

# ---------- SAFETY TIPS ----------
st.write("")
st.markdown(
    f'<div class="section-title rtl-block">{t["tips_title"]}</div>',
    unsafe_allow_html=True,
)

tip_cols = st.columns(3)
for col, (icon, title, text) in zip(tip_cols, t["tips"]):
    with col:
        st.markdown(
            f"""
<div class="tip-card">
    <div class="tip-icon">{icon}</div>
    <div class="tip-title">{title}</div>
    <div class="tip-text">{text}</div>
</div>
""",
            unsafe_allow_html=True,
        )

# ---------- FOOTER ----------
st.write("")
st.divider()
st.markdown(
    f'<div class="footer">{t["footer"]}</div>',
    unsafe_allow_html=True,
)



  

