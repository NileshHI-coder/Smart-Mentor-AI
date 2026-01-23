import streamlit as st

# ---------- Page Config ----------
st.set_page_config(
    page_title="Smart Mentor AI",
    page_icon="🎓",
    layout="centered"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}
.title {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    opacity: 0.85;
}
.card {
    background: linear-gradient(145deg, #1e293b, #020617);
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 15px 30px rgba(0,0,0,0.6);
    margin-top: 30px;
}
.stButton>button {
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    color: white;
    border-radius: 14px;
    height: 50px;
    font-size: 18px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("<div class='title'>🎓 Smart Mentor AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI-powered Career Guidance Platform</div><br>", unsafe_allow_html=True)

# ---------- Career Data ----------
careers = {
    "Web Developer": {
        "icon": "🌐",
        "desc": "Build modern websites and web applications.",
        "skills": "HTML, CSS, JavaScript, React, Backend",
        "roadmap": "Frontend → Projects → Backend → Deployment"
    },
    "Data Scientist": {
        "icon": "📊",
        "desc": "Analyze data and extract meaningful insights.",
        "skills": "Python, Statistics, Machine Learning",
        "roadmap": "Math → Python → ML → Real Data"
    },
    "AI / ML Engineer": {
        "icon": "🤖",
        "desc": "Develop intelligent systems using AI.",
        "skills": "Python, Deep Learning, NLP",
        "roadmap": "ML Basics → Models → Deploy"
    },
    "Cyber Security": {
        "icon": "🔐",
        "desc": "Protect systems from cyber threats.",
        "skills": "Linux, Networking, Security",
        "roadmap": "Basics → Labs → Certifications"
    },
    "Cloud Engineer": {
        "icon": "☁️",
        "desc": "Design and manage cloud infrastructure.",
        "skills": "AWS, Docker, DevOps",
        "roadmap": "Cloud Basics → CI/CD → Scaling"
    },
    "Mobile App Developer": {
        "icon": "📱",
        "desc": "Create mobile apps for Android & iOS.",
        "skills": "Flutter, React Native",
        "roadmap": "UI → APIs → App Store"
    }
}

# ---------- Career Selection ----------
st.subheader("🎯 Choose Your Career Path")

career_choice = st.selectbox(
    "Select one career",
    ["-- Select a career --"] + list(careers.keys())
)

# ---------- Ask Mentor ----------
if st.button("🚀 Ask Mentor"):
    if career_choice == "-- Select a career --":
        st.warning("Please select a career option")
    else:
        c = careers[career_choice]

        st.markdown(f"""
        <div class="card">
            <h2>{c['icon']} {career_choice}</h2>
            <p><b>What you'll do:</b><br>{c['desc']}</p>
            <p><b>Skills Required:</b><br>{c['skills']}</p>
            <p><b>Learning Roadmap:</b><br>{c['roadmap']}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("<br><center>⚡ Smart Mentor AI • Hackathon Prototype</center>", unsafe_allow_html=True)
