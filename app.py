"""
AI Career Mentor for Students - Main Streamlit Application
"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import os
from dotenv import load_dotenv

from resume_parser import ResumeParser
from ai_analyzer import AIAnalyzer
from database import AnalysisDatabase


# Load environment variables
load_dotenv()

# ========================
# PAGE CONFIGURATION
# ========================
st.set_page_config(
    page_title="AI Career Mentor for Students",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Main background */
    .main { background-color: #f8f9fa; }
    
    /* Header styling */
    h1 { color: #1f3a93; font-weight: 700; }
    h2 { color: #2d5aa8; font-weight: 600; }
    h3 { color: #3d6cb9; font-weight: 600; }
    
    /* Card styling */
    .card { 
        background: white; 
        padding: 20px; 
        border-radius: 10px; 
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #1f3a93 0%, #2d5aa8 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(31, 58, 147, 0.3);
    }
    
    /* Metric styling */
    .metric { padding: 15px; background: #f0f4ff; border-radius: 8px; }
    
    /* Success message */
    .success { color: #28a745; font-weight: 600; }
    .error { color: #dc3545; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ========================
# SESSION STATE INITIALIZATION
# ========================
if 'db' not in st.session_state:
    st.session_state.db = AnalysisDatabase()

if 'current_user' not in st.session_state:
    st.session_state.current_user = None

if 'current_analysis' not in st.session_state:
    st.session_state.current_analysis = None

# ========================
# HELPER FUNCTION - DISPLAY RESULTS
# ========================
def _display_analysis_results(analysis_data: dict):
    """Display comprehensive analysis results."""
    
    st.markdown("---")
    st.markdown("## 📊 Comprehensive Career Analysis Report")
    
    # Match Score Section
    col1, col2, col3, col4 = st.columns(4)
    
    match_score = analysis_data.get('match_score', 0)
    ats_score = analysis_data.get('ats_data', {}).get('ats_score', 0)
    formatting_score = analysis_data.get('ats_data', {}).get('formatting_score', 0)
    keyword_score = analysis_data.get('ats_data', {}).get('keyword_match_score', 0)
    
    with col1:
        st.metric("📊 Match Score", f"{match_score}%")
    with col2:
        st.metric("🤖 ATS Score", f"{ats_score}%")
    with col3:
        st.metric("📝 Formatting", f"{formatting_score}%")
    with col4:
        st.metric("🔑 Keywords", f"{keyword_score}%")
    
    # Gauge Chart for Match Score
    st.markdown("### Match Score Visualization")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig_match = go.Figure(data=[go.Indicator(
            mode="gauge+number",
            value=match_score,
            title={'text': "Resume Match %"},
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 40], 'color': "#ff6b6b"},
                    {'range': [40, 70], 'color': "#ffd93d"},
                    {'range': [70, 100], 'color': "#6bcf7f"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        )])
        fig_match.update_layout(height=400, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_match, use_container_width=True)
    
    with col2:
        fig_ats = go.Figure(data=[go.Indicator(
            mode="gauge+number",
            value=ats_score,
            title={'text': "ATS Score %"},
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkgreen"},
                'steps': [
                    {'range': [0, 50], 'color': "#ffcccb"},
                    {'range': [50, 80], 'color': "#fff4cc"},
                    {'range': [80, 100], 'color': "#ccffcc"}
                ]
            }
        )])
        fig_ats.update_layout(height=400, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_ats, use_container_width=True)
    
    # Analysis Summary
    st.markdown("### 📝 Summary")
    st.info(analysis_data.get('match_summary', 'N/A'))
    
    # Skills Section
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ✅ Skills Found")
        skills_found = analysis_data.get('skills_found', [])
        if skills_found:
            for skill in skills_found:
                st.markdown(f"• **{skill}**")
        else:
            st.write("No matching skills identified")
    
    with col2:
        st.markdown("### ❌ Missing Skills")
        missing_skills = analysis_data.get('missing_skills', [])
        if missing_skills:
            for skill in missing_skills:
                st.markdown(f"• {skill}")
        else:
            st.write("No significant skill gaps")
    
    # Strengths and Improvements
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💪 Your Strengths")
        strengths = analysis_data.get('strengths', [])
        if strengths:
            for i, strength in enumerate(strengths, 1):
                st.markdown(f"{i}. {strength}")
        else:
            st.write("N/A")
    
    with col2:
        st.markdown("### 🎯 Improvement Suggestions")
        improvements = analysis_data.get('improvements', [])
        if improvements:
            for i, improvement in enumerate(improvements, 1):
                st.markdown(f"{i}. {improvement}")
        else:
            st.write("N/A")
    
    # ATS Optimization Tips
    st.markdown("### 🚀 ATS Optimization Tips")
    ats_tips = analysis_data.get('ats_tips', [])
    if ats_tips:
        for i, tip in enumerate(ats_tips, 1):
            st.markdown(f"{i}. {tip}")
    else:
        st.write("N/A")
    
    # Learning Roadmap
    st.markdown("### 📚 4-Week Learning Roadmap")
    
    roadmap = analysis_data.get('learning_roadmap', {})
    if roadmap:
        col1, col2, col3, col4 = st.columns(4)
        
        weeks = ['week_1', 'week_2', 'week_3', 'week_4']
        columns = [col1, col2, col3, col4]
        
        for col, week in zip(columns, weeks):
            with col:
                st.markdown(f"**Week {week.split('_')[1]}**")
                content = roadmap.get(week, 'N/A')
                st.markdown(f"```\n{content}\n```")
    else:
        st.write("No roadmap generated")
    
    # Critical Keywords
    st.markdown("### 🔑 Top Keywords to Include")
    keywords = analysis_data.get('top_3_keywords', [])
    if keywords:
        keyword_cols = st.columns(len(keywords))
        for col, keyword in zip(keyword_cols, keywords):
            with col:
                st.info(f"**{keyword}**")
    
    # ATS Optimization Details
    st.markdown("### 🤖 Detailed ATS Analysis")
    ats_data = analysis_data.get('ats_data', {})
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Formatting Score", f"{ats_data.get('formatting_score', 0)}%")
    with col2:
        st.metric("Keyword Match", f"{ats_data.get('keyword_match_score', 0)}%")
    with col3:
        st.metric("Overall ATS", f"{ats_data.get('ats_score', 0)}%")
    
    if ats_data.get('critical_missing_keywords'):
        st.warning(f"**Critical Missing Keywords:** {', '.join(ats_data['critical_missing_keywords'])}")
    
    if ats_data.get('optimization_tips'):
        st.markdown("**ATS Optimization Steps:**")
        for tip in ats_data['optimization_tips']:
            st.markdown(f"- {tip}")
    
    # Export/Share option
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📥 Download Report", use_container_width=True):
            st.info("Report saved to your analysis history!")
    with col2:
        if st.button("🔄 Run Another Analysis", use_container_width=True):
            st.session_state.current_analysis_data = None
            st.rerun()

# ========================
# SIDEBAR - USER MANAGEMENT
# ========================
with st.sidebar:
    st.markdown("### 👤 User Profile")
    
    if not st.session_state.current_user:
        username = st.text_input(
            "Enter your name",
            placeholder="e.g., John Doe",
            key="username_input"
        )
        
        if username:
            user_id = st.session_state.db.get_or_create_user(username)
            st.session_state.current_user = {
                'username': username,
                'user_id': user_id
            }
            st.success(f"Welcome, {username}! 🎉")
    else:
        st.markdown(f"**Logged in as:** {st.session_state.current_user['username']}")
        
        if st.button("🔄 Switch User", use_container_width=True):
            st.session_state.current_user = None
            st.rerun()
    
    st.markdown("---")
    
    # Previous analyses
    if st.session_state.current_user:
        st.markdown("### 📚 Previous Analyses")
        analyses = st.session_state.db.get_user_analyses(st.session_state.current_user['user_id'])
        
        if analyses:
            for analysis in analyses:
                col1, col2 = st.columns([3, 1])
                with col1:
                    if st.button(
                        f"📄 {analysis['resume_name'][:15]}... → {analysis['job_title'][:15]}...\n"
                        f"Score: {analysis['match_score']}% | {analysis['created_at']}",
                        key=f"analysis_{analysis['analysis_id']}"
                    ):
                        st.session_state.current_analysis = analysis['analysis_id']
                        st.rerun()
        else:
            st.info("No previous analyses yet. Create your first one!")

# ========================
# MAIN CONTENT AREA
# ========================
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("# 🎓 AI Career Mentor for Students")
    st.markdown("*Your personal guide to landing the perfect internship or job*")

st.markdown("---")

# If viewing previous analysis
if st.session_state.current_analysis:
    st.markdown("### 📊 Previous Analysis Report")
    analysis_data = st.session_state.db.get_analysis_by_id(st.session_state.current_analysis)
    
    if analysis_data:
        _display_analysis_results(analysis_data)
        
        if st.button("← Back to New Analysis"):
            st.session_state.current_analysis = None
            st.rerun()
    
    st.stop()

# Main analysis interface
if not st.session_state.current_user:
    st.warning("👉 Please enter your name in the sidebar to get started!")
    st.stop()

# ========================
# UPLOAD & INPUT SECTION
# ========================
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📄 Step 1: Upload Your Resume")
    uploaded_file = st.file_uploader(
        "Choose a PDF resume",
        type=["pdf"],
        help="Upload your resume in PDF format"
    )

with col2:
    st.markdown("### 📋 Step 2: Enter Job Description")
    jd_text = st.text_area(
        "Paste the job/internship description",
        placeholder="Paste the complete job description here...",
        height=200,
        help="Include job title, responsibilities, requirements, and any other relevant details"
    )

# ========================
# ANALYSIS EXECUTION
# ========================
if uploaded_file and jd_text:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        analyze_button = st.button(
            "🚀 Analyze Resume & JD",
            use_container_width=True,
            type="primary"
        )
    
    with col2:
        interview_button = st.button(
            "🎤 Generate Interview Questions",
            use_container_width=True
        )
    
    if analyze_button:
        with st.spinner("🔍 Analyzing your resume and job description..."):
            try:
                # Parse resume
                resume_text = ResumeParser.extract_text_from_pdf(uploaded_file)
                resume_text = ResumeParser.clean_text(resume_text)
                
                # Initialize AI analyzer
                analyzer = AIAnalyzer()
                
                # Perform analysis
                analysis_data = analyzer.analyze_resume_vs_jd(resume_text, jd_text)
                
                # Get ATS score
                ats_data = analyzer.get_ats_score(resume_text, jd_text)
                analysis_data['ats_data'] = ats_data
                
                # Save to database
                analysis_id = st.session_state.db.save_analysis(
                    st.session_state.current_user['user_id'],
                    uploaded_file.name,
                    jd_text.split('\n')[0][:50],  # Job title from first line
                    analysis_data
                )
                
                st.session_state.current_analysis_data = analysis_data
                st.success("✅ Analysis complete!")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    if interview_button:
        with st.spinner("🎤 Generating interview questions..."):
            try:
                resume_text = ResumeParser.extract_text_from_pdf(uploaded_file)
                resume_text = ResumeParser.clean_text(resume_text)
                
                analyzer = AIAnalyzer()
                questions = analyzer.generate_interview_questions(resume_text, jd_text)
                
                st.session_state.interview_questions = questions
                st.success("✅ Interview questions generated!")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# ========================
# DISPLAY RESULTS
# ========================
if 'current_analysis_data' in st.session_state:
    _display_analysis_results(st.session_state.current_analysis_data)

# ========================
# DISPLAY INTERVIEW QUESTIONS
# ========================
if 'interview_questions' in st.session_state:
    st.markdown("---")
    st.markdown("## 🎤 Mock Interview Questions")
    
    with st.container():
        questions = st.session_state.interview_questions
        for i, question in enumerate(questions, 1):
            with st.expander(f"Question {i}"):
                st.markdown(f"**{question}**")
                st.markdown("*Tip: Consider your experience and how it relates to the role*")

# ========================
# FOOTER
# ========================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 12px;'>
    <p>🎓 AI Career Mentor for Students | Powered by Google Gemini</p>
    <p>© 2024 | Helping students land their dream internships and jobs</p>
</div>
""", unsafe_allow_html=True)
