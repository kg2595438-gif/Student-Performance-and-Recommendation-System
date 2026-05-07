import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import plotly.graph_objects as go
from agent import StudentAgent

# Must be the first Streamlit command
st.set_page_config(page_title="Student Performance Analyzer", layout="wide")

# Custom CSS for 3D UI/UX
st.markdown("""
<style>
    /* Global Background Gradient */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #252542 100%);
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    /* 3D Cards / Glassmorphism */
    div.css-1r6slb0, div.css-12oz5g7 {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        padding: 20px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    div.css-1r6slb0:hover, div.css-12oz5g7:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.5);
    }
    
    /* Headers */
    h1, h2, h3 {
        text-shadow: 2px 2px 4px rgba(0,0,0,0.4);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #6e8efb, #a777e3);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 24px;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

# --- Login System ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

def login_page():
    # Hide sidebar and header during login to make it look like a standalone authentic page
    st.markdown("""
    <style>
        [data-testid="stSidebar"] {display: none;}
        [data-testid="stHeader"] {display: none;}
        .login-title {
            text-align: center;
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: -15px;
            background: linear-gradient(135deg, #6e8efb, #a777e3);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .login-subtitle {
            text-align: center;
            color: #A0A0B0;
            font-size: 1.1rem;
            margin-bottom: 30px;
        }
        /* Make form background glassmorphic */
        [data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        }
    </style>
    """, unsafe_allow_html=True)

    # Vertical spacer for centering
    for _ in range(3):
        st.write("")
    
    col1, col2, col3 = st.columns([1, 1.2, 1])
    
    with col2:
        st.markdown("<h1 class='login-title'>Student Portal</h1>", unsafe_allow_html=True)
        st.markdown("<p class='login-subtitle'>Welcome back! Please sign in to continue.</p>", unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=False):
            st.markdown("### Secure Sign In 🔒")
            username = st.text_input("Email / Username", placeholder="student@university.edu")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            
            st.checkbox("Remember my device")
            
            submit = st.form_submit_button("Log In", use_container_width=True)
            
            if submit:
                if username == "admin" and password == "admin":
                    st.session_state['logged_in'] = True
                    st.rerun()
                else:
                    st.error("Authentication failed. Please check your credentials. (Hint: admin/admin)")
        
        st.markdown("""
        <div style='text-align: center; margin-top: 25px;'>
            <a href='#' style='color: #6e8efb; text-decoration: none; font-size: 0.9rem; transition: 0.3s;'>Forgot your password?</a>
            <br><br>
            <span style='color: #A0A0B0; font-size: 0.9rem;'>Don't have an account? </span>
            <a href='#' style='color: #a777e3; text-decoration: none; font-weight: bold; font-size: 0.9rem; transition: 0.3s;'>Sign Up</a>
        </div>
        """, unsafe_allow_html=True)

if not st.session_state['logged_in']:
    login_page()
    st.stop()

# Logout Button in Sidebar
def logout():
    st.session_state['logged_in'] = False

st.sidebar.button("Logout", on_click=logout)
st.sidebar.markdown("---")

# Load Model and Scaler
@st.cache_resource
def load_models():
    try:
        with open('model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        return model, scaler
    except FileNotFoundError:
        return None, None

model, scaler = load_models()
agent = StudentAgent()

st.title("🎓 Agentic Student Performance Analyzer")
st.markdown("### & Career Recommendation System")

if model is None or scaler is None:
    st.error("Model files not found! Please train the model first by running `python model_trainer.py`.")
    st.stop()

# --- Sidebar Inputs ---
st.sidebar.header("📊 Enter Your Details")

st.sidebar.subheader("Subjects (Out of 100)")
math_marks = st.sidebar.slider("Math", 0, 100, 75)
prog_marks = st.sidebar.slider("Programming", 0, 100, 80)
dsa_marks = st.sidebar.slider("DSA", 0, 100, 70)
comm_marks = st.sidebar.slider("Communication", 0, 100, 85)

st.sidebar.subheader("General Info")
attendance = st.sidebar.slider("Attendance %", 0, 100, 80)
study_hours = st.sidebar.slider("Daily Study Hours", 0.0, 10.0, 4.0, 0.5)

st.sidebar.subheader("Skills (Out of 10)")
python_skill = st.sidebar.slider("Python Skill", 1, 10, 7)
dsa_skill = st.sidebar.slider("DSA Skill", 1, 10, 6)
comm_skill = st.sidebar.slider("Communication Skill", 1, 10, 8)

st.sidebar.subheader("Career Interests")
interests = st.sidebar.multiselect("Select your interests", 
                                   ["AI/ML", "Web Development", "Cybersecurity", "Data Science", "Cloud Computing"])

# Data Preparation
input_data = pd.DataFrame({
    'Math_Marks': [math_marks],
    'Programming_Marks': [prog_marks],
    'DSA_Marks': [dsa_marks],
    'Communication_Marks': [comm_marks],
    'Attendance_Percentage': [attendance],
    'Daily_Study_Hours': [study_hours],
    'Python_Skill': [python_skill],
    'DSA_Skill': [dsa_skill],
    'Communication_Skill': [comm_skill]
})

marks_dict = {
    'Math': math_marks,
    'Programming': prog_marks,
    'DSA': dsa_marks,
    'Communication': comm_marks
}
skills_dict = {
    'Python': python_skill,
    'DSA': dsa_skill,
    'Communication': comm_skill
}

# Analyze Button
if st.sidebar.button("Analyze My Profile"):
    # Scaling and Prediction
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]
    probabilities = model.predict_proba(input_scaled)[0]
    confidence = max(probabilities) * 100

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown(f"### Predicted Performance: **{prediction}**")
        st.progress(int(confidence))
        st.caption(f"Confidence: {confidence:.2f}%")

        # Agent Analysis
        weak_areas, issues, feedback = agent.analyze_performance(marks_dict, attendance, study_hours, prediction)
        st.markdown("#### 📝 Agent Feedback")
        st.info(feedback)
        
        st.markdown("#### ⚠️ Weak Areas Identified")
        if weak_areas or issues:
            for w in weak_areas:
                st.write(f"- {w}")
            for i in issues:
                st.write(f"- {i}")
        else:
            st.success("No critical weak areas identified! Keep it up.")

    with col2:
        # Visualizations
        st.markdown("#### 🕸️ Skill Radar")
        radar_df = pd.DataFrame(dict(
            r=[python_skill, dsa_skill, comm_skill],
            theta=['Python', 'DSA', 'Communication']
        ))
        fig_radar = px.line_polar(radar_df, r='r', theta='theta', line_close=True, range_r=[0, 10])
        fig_radar.update_traces(fill='toself', fillcolor='rgba(110, 142, 251, 0.5)', line_color='#a777e3')
        fig_radar.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_radar, use_container_width=True)

    st.markdown("---")

    # Career Recommendations
    st.markdown("### 🚀 Career Recommendations")
    recommendations = agent.recommend_career(skills_dict, interests, prediction)
    
    for rec in recommendations:
        st.success(f"**{rec['career']}**\n\n*Why:* {rec['reason']}")

    st.markdown("---")
    
    # Weekly Plan
    st.markdown("### 📅 Personalized Weekly Plan")
    plan = agent.generate_weekly_plan(weak_areas, issues)
    st.markdown(plan)

    st.markdown("---")
    
    # Feature 1: Peer Comparison
    st.markdown("### 📊 Peer Comparison")
    try:
        df = pd.read_csv("student_data.csv")
        avg_math = df['Math_Marks'].mean()
        avg_prog = df['Programming_Marks'].mean()
        avg_dsa = df['DSA_Marks'].mean()
        avg_comm = df['Communication_Marks'].mean()
        
        comp_df = pd.DataFrame({
            'Subject': ['Math', 'Programming', 'DSA', 'Communication', 'Math', 'Programming', 'DSA', 'Communication'],
            'Score': [math_marks, prog_marks, dsa_marks, comm_marks, avg_math, avg_prog, avg_dsa, avg_comm],
            'Type': ['You', 'You', 'You', 'You', 'Class Average', 'Class Average', 'Class Average', 'Class Average']
        })
        
        fig_comp = px.bar(comp_df, x='Subject', y='Score', color='Type', barmode='group',
                          title="Your Scores vs Class Average",
                          color_discrete_map={"You": "#6e8efb", "Class Average": "#a777e3"})
        fig_comp.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig_comp, use_container_width=True)
    except:
        st.info("Peer comparison data is currently unavailable.")

    # Feature 2: Recommended Resources
    if weak_areas:
        st.markdown("### 📚 Recommended Resources")
        st.caption("Curated resources based on your weak areas.")
        cols = st.columns(len(weak_areas) if len(weak_areas) > 0 else 1)
        for idx, area in enumerate(weak_areas):
            with cols[idx % len(cols)]:
                st.markdown(f"**{area}**")
                if "Math" in area:
                    st.markdown("🔗 [Khan Academy](https://www.khanacademy.org/math)")
                    st.markdown("🔗 [MIT OpenCourseWare](https://ocw.mit.edu/)")
                elif "Programming" in area or "Python" in area:
                    st.markdown("🔗 [FreeCodeCamp](https://www.freecodecamp.org/)")
                    st.markdown("🔗 [Codecademy](https://www.codecademy.com/)")
                elif "DSA" in area:
                    st.markdown("🔗 [LeetCode](https://leetcode.com/)")
                    st.markdown("🔗 [GeeksforGeeks](https://www.geeksforgeeks.org/)")
                elif "Communication" in area:
                    st.markdown("🔗 [Coursera - Communication](https://www.coursera.org/)")
                    st.markdown("🔗 [Toastmasters](https://www.toastmasters.org/)")
                else:
                    st.markdown("🔗 [Search on YouTube](https://www.youtube.com/)")

    st.markdown("---")
    
    # Feature 3: Download Report
    st.markdown("### 📥 Export Your Report")
    report_content = f"--- STUDENT PERFORMANCE REPORT ---\n\n"
    report_content += f"Predicted Performance: {prediction}\n\n"
    report_content += "--- Agent Feedback ---\n" + feedback + "\n\n"
    report_content += "--- Career Recommendations ---\n"
    for rec in recommendations:
        report_content += f"- {rec['career']}: {rec['reason']}\n"
    report_content += "\n--- Weekly Plan ---\n" + plan
    
    st.download_button(
        label="Download Full Report (.txt)",
        data=report_content,
        file_name="student_performance_report.txt",
        mime="text/plain",
        use_container_width=True
    )

else:
    st.info("👈 Enter your details in the sidebar and click 'Analyze My Profile' to get started.")
    
    # Placeholder decorative charts
    st.markdown("### Sample Class Performance Distribution")
    try:
        df = pd.read_csv("student_data.csv")
        fig = px.histogram(df, x="Performance_Category", color="Performance_Category", 
                           title="Dataset Overview",
                           color_discrete_map={"Excellent": "#00CC96", "Average": "#FFA15A", "At Risk": "#EF553B"})
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig, use_container_width=True)
    except:
        st.warning("Sample data not available. Train the model first.")
