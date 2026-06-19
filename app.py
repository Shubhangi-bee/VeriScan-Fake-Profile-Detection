import streamlit as st
import pandas as pd
import numpy as np
import joblib

from suspicious_words import SUSPICIOUS_WORDS

# Set custom cyberpunk neon Streamlit theme
NEON_GREEN = "#39ff14"
BLACK = "#101014"
SIDEBAR_COLOR = "#191926"

st.set_page_config(
    page_title="VeriScan",
    layout="centered",
    initial_sidebar_state="expanded"
)

def cyberpunk_css():
    st.markdown(f"""
    <style>
    html, body, [class^="css"] {{
        background-color: {BLACK} !important;
        color: white !important;
    }}
    .css-1d391kg {{  /* streamlit button */
        background: linear-gradient(90deg, {NEON_GREEN} 40%, #00fff7 100%) !important;
        color: {BLACK} !important;
        font-weight: bold;
        border: none !important;
        border-radius: 10px !important;
        box-shadow: 0 0 12px {NEON_GREEN};
    }}
    .stButton > button {{
        background: linear-gradient(90deg, {NEON_GREEN} 40%, #00fff7 100%) !important;
        color: {BLACK} !important;
        font-weight: bold !important;
        border: none !important;
        border-radius: 10px !important;
        box-shadow: 0 0 18px {NEON_GREEN};
    }}
    .stTextInput > label, .stSlider > label, .stNumberInput > label, .stRadio > label {{
        color: {NEON_GREEN} !important;
        font-weight: bold;
    }}
    .stSidebar, .css-6qob1r {{
        background-color: {SIDEBAR_COLOR} !important;
        color: {NEON_GREEN} !important;
        font-weight: bold;
        box-shadow: 0 0 20px {NEON_GREEN};
    }}
    .stSlider > div[data-baseweb="slider"] > div {{
        background: {NEON_GREEN} !important;
    }}
    .st-bd, .css-1v3fvcr {{
        color: white !important;
    }}
    h1, h2, h3, h4, h5, h6 {{
        color: {NEON_GREEN} !important;
        text-shadow: 0 0 10px #00ffbb;
    }}
    </style>
    """, unsafe_allow_html=True)

cyberpunk_css()

# Load trained model
@st.cache_resource(show_spinner=False)
def load_model():
    return joblib.load("model.pkl")

model = load_model()
RISK_LEVELS = [
    (0, 30, "Low Risk", "#12ff28"),
    (30, 60, "Medium Risk", "#fff200"),
    (60, 100, "High Risk", "#ff0064")
]

feature_names = [
    "profile_pic",
    "nums_length_username",
    "fullname_words",
    "nums_length_fullname",
    "name_equals_username",
    "description_length",
    "external_url",
    "private",
    "posts",
    "followers",
    "follows",
]

# Sidebar navigation
st.sidebar.title("VeriScan Menu")
if "page" not in st.session_state:
    st.session_state["page"] = "About VeriScan"

page = st.sidebar.radio(
    "Go to",
    ("About VeriScan", "Scan Profile", "Risk Report"),
    index=("About VeriScan", "Scan Profile", "Risk Report").index(st.session_state["page"]),
    format_func=lambda x: {
        "About VeriScan": "🟢 About VeriScan",
        "Scan Profile":  "💻 Scan a Profile",
        "Risk Report":   "⚡ Risk Report"
    }[x]
)

st.session_state["page"] = page

st.sidebar.markdown("---")
st.sidebar.markdown(
    f'<div style="color:{NEON_GREEN};margin-top:30px;font-size:13px;text-align:center;">Made with 💚 </div>',
    unsafe_allow_html=True
)

if "fake_probability" not in st.session_state:
    st.session_state["fake_probability"] = None

if "input_data" not in st.session_state:
    st.session_state["input_data"] = None

if "scan_inputs" not in st.session_state:
    st.session_state["scan_inputs"] = {
        "profile_pic": 1,
        "external_url": 0,
        "private": 0,
        "nums_length_username": 0,
        "fullname_words": 2,
        "nums_length_fullname": 0,
        "name_equals_username": 0,
        "description_length": 40,
        "bio_text": "",
        "posts": 30,
        "followers": 300,
        "follows": 200
    }

if page == "About VeriScan":
    st.title("VeriScan — Scan Social Profiles. Detect Scams. Stay Safe.")
    st.markdown(
        f"""
        <div style="font-size:17px;">
            ⭐ <b>VeriScan</b> uses machine learning and a suite of behavioral and profile signals to detect suspicious Instagram accounts.<br><br>
            💡 Trained on real Instagram data, VeriScan helps spot <span style="color:{NEON_GREEN};">fake or scam profiles</span> so you can stay safe online.
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("---")
    if st.button("🚀 Scan a Profile", use_container_width=True):
        st.session_state["page"] = "Scan Profile"
        st.rerun()

elif page == "Scan Profile":
    st.title("Scan an Instagram Profile")
    st.markdown("🔗 <b>Paste any Instagram profile link (for demo only):</b>", unsafe_allow_html=True)
    profile_link = st.text_input("Instagram Profile URL", placeholder="https://instagram.com/example_user")
    st.markdown("---")
    st.markdown("🧩 <b>Fill in profile details:</b>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        profile_pic = st.selectbox(
            "Profile Picture?",
            [1, 0],
            index=[1,0].index(st.session_state["scan_inputs"]["profile_pic"]),
            format_func=lambda x: "Yes" if x==1 else "No"
        )
    with col2:
        external_url = st.selectbox(
            "External URL?",
            [1, 0],
            index=[1,0].index(st.session_state["scan_inputs"]["external_url"]),
            format_func=lambda x: "Yes" if x==1 else "No"
        )
    with col3:
        private = st.selectbox(
            "Private Account?",
            [1, 0],
            index=[1,0].index(st.session_state["scan_inputs"]["private"]),
            format_func=lambda x: "Yes" if x==1 else "No"
        )

    c1, c2, c3 = st.columns(3)
    with c1:
        nums_length_username = st.number_input(
            "Digits in Username",
            min_value=0,
            max_value=10,
            value=st.session_state["scan_inputs"]["nums_length_username"]
        )
        fullname_words = st.number_input(
            "Full Name Words",
            min_value=1,
            max_value=5,
            value=st.session_state["scan_inputs"]["fullname_words"]
        )
        nums_length_fullname = st.number_input(
            "Digits in Full Name",
            min_value=0,
            max_value=10,
            value=st.session_state["scan_inputs"]["nums_length_fullname"]
        )
    with c2:
        name_equals_username = st.radio(
            "Name = Username?",
            [1,0],
            index=[1,0].index(st.session_state["scan_inputs"]["name_equals_username"]),
            format_func=lambda x: "Yes" if x==1 else "No"
        )
        description_length = st.number_input(
            "Description Length",
            min_value=0,
            max_value=300,
            value=st.session_state["scan_inputs"]["description_length"]
        )
        bio_text = st.text_input(
            "Bio Text (for demo)",
            value=st.session_state["scan_inputs"]["bio_text"]
        )
    with c3:
        posts = st.number_input(
            "# Posts",
            min_value=0,
            max_value=5000,
            value=st.session_state["scan_inputs"]["posts"]
        )
        followers = st.number_input(
            "# Followers",
            min_value=0,
            max_value=1_000_000,
            value=st.session_state["scan_inputs"]["followers"]
        )
        follows = st.number_input(
            "# Follows",
            min_value=0,
            max_value=10_000,
            value=st.session_state["scan_inputs"]["follows"]
        )

    st.markdown("---")
    if st.button("⚡ Run VeriScan", use_container_width=True):
        st.session_state["scan_inputs"].update({
            "profile_pic": profile_pic,
            "external_url": external_url,
            "private": private,
            "nums_length_username": nums_length_username,
            "fullname_words": fullname_words,
            "nums_length_fullname": nums_length_fullname,
            "name_equals_username": name_equals_username,
            "description_length": description_length,
            "bio_text": bio_text,
            "posts": posts,
            "followers": followers,
            "follows": follows
        })
        st.session_state["bio_text"] = bio_text
        feature_values = [
            profile_pic,
            nums_length_username,
            fullname_words,
            nums_length_fullname,
            name_equals_username,
            description_length,
            external_url,
            private,
            posts,
            followers,
            follows
        ]
        input_df = pd.DataFrame([feature_values], columns=feature_names)
        probability = model.predict_proba(input_df)[0][1] * 100 # Probability of 'fake' class, as percentage
        st.session_state["fake_probability"] = probability
        st.session_state["input_data"] = dict(zip(feature_names, feature_values))
        st.session_state["page"] = "Risk Report"
        st.rerun()

elif page == "Risk Report":
    st.title("⚡ VeriScan Risk Report")
    if st.session_state.get("fake_probability") is None:
        st.warning("Please scan a profile first on the 'Scan Profile' page!")
    else:
        prob = st.session_state["fake_probability"]
        risk_level = next(
            (label for min_p, max_p, label, _ in RISK_LEVELS if min_p <= prob < max_p),
            "Unknown"
        )
        risk_color = next(
            (color for min_p, max_p, _, color in RISK_LEVELS if min_p <= prob < max_p),
            "#FFFFFF"
        )

        st.markdown(f"""
        <div style="font-size:36px;color:{risk_color};font-weight:bold;letter-spacing:1px;">
            Fake Probability: {prob:.1f}% <br>
            <span style="font-size:28px;color:{risk_color}; text-shadow:0 0 8px {risk_color};">
                Risk Level: {risk_level}
            </span>
        </div>
        """, unsafe_allow_html=True)
        st.progress(int(prob))

        st.markdown("---")
        st.subheader("Possible Red Flags 🕵️‍♂️")
        red_flags = []
        data = st.session_state["input_data"]
        if data["follows"] > 750:
            red_flags.append("Very high following count")
        if data["followers"] == 0 or (data["followers"] > 0 and data["follows"] / (data["followers"] + 1) > 3):
            red_flags.append("Low follower ratio")
        if data["posts"] <= 3:
            red_flags.append("Few posts")
        if data["profile_pic"] == 0:
            red_flags.append("No profile picture")
        if data["external_url"] == 1:
            red_flags.append("Profile has suspicious external link")
        if data["description_length"] < 5:
            red_flags.append("Very short profile description")
        # Check for suspicious words in bio
        if "bio_text" in st.session_state:
          bio = st.session_state["bio_text"].lower()

          matches = [word for word in SUSPICIOUS_WORDS if word in bio]
          score = len(matches)
          bio_risk_score = score * 5

          if score > 0:
              red_flags.append(f"{score} suspicious keywords detected in bio")

              st.warning(f"Detected keywords: {', '.join(matches[:5])}")
              st.info(f"Bio Suspicion Score: {bio_risk_score}")
        if not red_flags:
            red_flags.append("No major red flags detected.")

        st.markdown(
            "<ul style='color:"+NEON_GREEN+";font-size:18px;'>"+''.join([f"<li>{flag}</li>" for flag in red_flags])+"</ul>",
            unsafe_allow_html=True
        )

        st.markdown("---")
        st.subheader("Profile Comparison 📊")

        typical_real_profile = {
            "posts": 45,
            "followers": 1200,
            "follows": 350,
            "description_length": 60
        }

        comparison_df = pd.DataFrame({
            "Feature": ["Posts", "Followers", "Following", "Bio Length"],
            "Scanned Profile": [
                data["posts"],
                data["followers"],
                data["follows"],
                data["description_length"]
            ],
            "Typical Real Profile": [
                typical_real_profile["posts"],
                typical_real_profile["followers"],
                typical_real_profile["follows"],
                typical_real_profile["description_length"]
            ]
        })

        st.dataframe(comparison_df, use_container_width=True)
        st.subheader("How to Stay Safe 🛡️")
        st.markdown(
            f"""
            <ul style="color:{NEON_GREEN}; font-size:18px;">
              <li>Do <b>not</b> send money to untrusted users</li>
              <li>Avoid clicking suspicious links</li>
              <li>Report suspicious accounts to Instagram</li>
              <li>Protect your personal information</li>
            </ul>
            """,
            unsafe_allow_html=True
        )
        st.markdown("---")
        st.markdown(
            f"<p style='color:gray;font-size:14px;text-align:center;'>VeriScan is for educational and demonstration purposes only.</p>",
            unsafe_allow_html=True
        )