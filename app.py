import streamlit as st
from services.workflow import (
    run_resume_screening,
    run_skill_gap_analysis,
    run_candidate_scoring,
    run_cover_letter_generator,
    run_resume_improvements
)
from core.file_reader import read_any

# --- OpenTelemetry + Jaeger ---
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import Resource
import logging
from functools import wraps

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("resume_bot")

# Set up tracing
resource = Resource.create({"service.name": "resume-screening-bot"})
trace.set_tracer_provider(TracerProvider(resource=resource))
tracer = trace.get_tracer(__name__)

# Export traces to Jaeger
jaeger_exporter = JaegerExporter(
    agent_host_name="localhost",  # change if Jaeger runs elsewhere
    agent_port=6831,
)
trace.get_tracer_provider().add_span_processor(BatchSpanProcessor(jaeger_exporter))


# ---- Decorator for tracing ----
def traced_span(name):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            with tracer.start_as_current_span(name) as span:
                logger.info(f"Started span: {name}")
                try:
                    result = func(*args, **kwargs)
                    span.set_attribute("function.name", func.__name__)
                    span.set_attribute("status", "success")
                    return result
                except Exception as e:
                    logger.error(f"Error in {name}: {e}")
                    span.record_exception(e)
                    span.set_attribute("status", "error")
                    raise
        return wrapper
    return decorator


# ---- Custom CSS for modern look ----
def load_custom_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* Global Styles */
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            font-family: 'Inter', sans-serif;
        }
        
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }
        
        /* Headers */
        h1 {
            color: #2c3e50;
            font-weight: 700;
            text-align: center;
            margin-bottom: 0.5rem;
            font-size: 2.5rem;
        }
        
        h2, h3 {
            color: #34495e;
            font-weight: 600;
        }
        
        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
            border-right: 3px solid #e8ecf0;
        }
        
        [data-testid="stSidebar"] .css-1d391kg {
            padding-top: 2rem;
        }
        
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label {
            color: white !important;
        }
        
        /* Card Styling */
        .content-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 2rem;
            border-radius: 20px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            margin: 1rem 0;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .content-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
        }
        
        /* File Uploader Styling */
        .stFileUploader {
            background: rgba(255, 255, 255, 0.8);
            border-radius: 15px;
            padding: 1rem;
            border: 2px dashed #bdc3c7;
            transition: all 0.3s ease;
        }
        
        .stFileUploader:hover {
            border-color: #3498db;
            background: rgba(255, 255, 255, 0.95);
        }
        
        /* Tab Styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 0.5rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            color: #2c3e50;
            font-weight: 500;
            border: none;
            padding: 0.75rem 1.5rem;
            transition: all 0.3s ease;
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white !important;
            transform: scale(1.05);
        }
        
        /* Button Styling */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        }
        
        /* Metric Styling */
        [data-testid="metric-container"] {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 15px;
            padding: 1rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-left: 4px solid #3498db;
        }
        
        /* Text Area & Input Styling */
        .stTextArea textarea, .stTextInput input {
            border-radius: 10px;
            border: 2px solid #e8ecf0;
            background: rgba(255, 255, 255, 0.9);
            transition: all 0.3s ease;
        }
        
        .stTextArea textarea:focus, .stTextInput input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* Info Box Styling */
        .stInfo {
            background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
            border: none;
            border-radius: 15px;
            border-left: 4px solid #2196f3;
        }
        
        /* Success Box Styling */
        .stSuccess {
            background: linear-gradient(135deg, #e8f5e8 0%, #c8e6c9 100%);
            border: none;
            border-radius: 15px;
            border-left: 4px solid #4caf50;
        }
        
        /* Warning Box Styling */
        .stWarning {
            background: linear-gradient(135deg, #fff3e0 0%, #ffcc02 20%);
            border: none;
            border-radius: 15px;
            border-left: 4px solid #ff9800;
        }
        .stTabs [role="tab"] {
            font-weight: 500;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---- Wrapped functions with tracing ----
@traced_span("resume_screening")
def traced_resume_screening(resume_text, jd_text):
    return run_resume_screening(resume_text, jd_text)

@traced_span("skill_gap_analysis")
def traced_skill_gap_analysis(resume_text, jd_text):
    return run_skill_gap_analysis(resume_text, jd_text)

@traced_span("candidate_scoring")
def traced_candidate_scoring(resume_text, jd_text):
    return run_candidate_scoring(resume_text, jd_text)

@traced_span("cover_letter_generator")
def traced_cover_letter_generator(resume_text, jd_text):
    return run_cover_letter_generator(resume_text, jd_text)

@traced_span("resume_improvements")
def traced_resume_improvements(resume_text, jd_text):
    return run_resume_improvements(resume_text, jd_text)


# ---- Main App ----
def main():
    st.set_page_config(page_title="Resume Screening Bot", layout="wide", page_icon="📄")
    load_custom_css()

    # Sidebar
    with st.sidebar:
        st.markdown(
            """
            <div style='text-align: center; margin-bottom: 2rem;'>
                <div style='background: rgba(255,255,255,0.2); border-radius: 50%; width: 80px; height: 80px; margin: 0 auto 1rem auto; display: flex; align-items: center; justify-content: center; font-size: 2rem;'>
                    🎯
                </div>
                <h2 style='color: white; margin-bottom: 0.5rem; font-weight: 600;'>Resume Screening Bot</h2>
                <p style='color: rgba(255,255,255,0.9); font-size: 0.9rem; line-height: 1.5;'>
                    Upload your resume and job description to get instant insights, scoring, and tailored feedback.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.markdown("---")
        
        st.markdown(
            """
            <div style='background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem;'>
                <h4 style='color: white; margin-bottom: 0.5rem;'>📁 Supported Formats</h4>
                <ul style='color: rgba(255,255,255,0.9); margin: 0; padding-left: 1rem;'>
                    <li>PDF Documents</li>
                    <li>Word Files (.docx)</li>
                    <li>Text Files (.txt)</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.success("✨ AI-Powered Analysis")
        st.info("🔒 Secure & Private")
        st.warning("⚡ Instant Results")

    # Main header
    st.markdown(
        """
        <div style='text-align: center; margin-bottom: 2rem;'>
            <h1 style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;'>
                � Resume Screening & Feedback
            </h1>
            <p style='color: #7f8c8d; font-size: 1.2rem; font-weight: 400; max-width: 600px; margin: 0 auto; line-height: 1.6;'>
                An AI-powered assistant to evaluate resumes, identify skill gaps, and generate tailored career insights with precision.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # File upload section
    st.markdown(
        """
        <div class='content-card'>
            <h3 style='text-align: center; color: #2c3e50; margin-bottom: 1.5rem;'>📁 Upload Documents</h3>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("#### 📄 Resume")
        resume_file = st.file_uploader(
            "Choose your resume file", 
            type=["txt", "pdf", "docx"],
            key="resume",
            help="Upload your resume in PDF, DOCX, or TXT format"
        )
    with col2:
        st.markdown("#### 💼 Job Description")
        jd_file = st.file_uploader(
            "Choose job description file", 
            type=["txt", "pdf", "docx"],
            key="jd",
            help="Upload the job description in PDF, DOCX, or TXT format"
        )

    if resume_file and jd_file:
        resume_text = read_any(resume_file)
        jd_text = read_any(jd_file)

        st.markdown("<br>", unsafe_allow_html=True)
        
        # Analysis tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🎯 Screening Feedback",
            "� Skill Gap Analysis",
            "⭐ Candidate Scoring",
            "💌 Cover Letter Generator",
            "🚀 Resume Improvements"
        ])

        with tab1:
            st.markdown(
                """
                <div class='content-card'>
                    <h3 style='color: #2c3e50; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;'>
                        🎯 <span>Comprehensive Screening Feedback</span>
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            with st.spinner("� Analyzing resume against job requirements..."):
                result = traced_resume_screening(resume_text, jd_text)
                st.markdown(f"<div class='content-card'>{result}</div>", unsafe_allow_html=True)

        with tab2:
            st.markdown(
                """
                <div class='content-card'>
                    <h3 style='color: #2c3e50; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;'>
                        📊 <span>Detailed Skill Gap Analysis</span>
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            with st.spinner("� Identifying skill gaps and opportunities..."):
                result = traced_skill_gap_analysis(resume_text, jd_text)
                st.markdown(f"<div class='content-card'>{result}</div>", unsafe_allow_html=True)

        with tab3:
            st.markdown(
                """
                <div class='content-card'>
                    <h3 style='color: #2c3e50; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;'>
                        ⭐ <span>Candidate Scoring & Evaluation</span>
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            with st.spinner("🎯 Calculating comprehensive candidate score..."):
                result = traced_candidate_scoring(resume_text, jd_text)
                st.markdown(f"<div class='content-card'>{result}</div>", unsafe_allow_html=True)

        with tab4:
            st.markdown(
                """
                <div class='content-card'>
                    <h3 style='color: #2c3e50; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;'>
                        💌 <span>Personalized Cover Letter</span>
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            with st.spinner("✍️ Crafting your personalized cover letter..."):
                result = traced_cover_letter_generator(resume_text, jd_text)
                st.markdown(f"<div class='content-card'>{result}</div>", unsafe_allow_html=True)

        with tab5:
            st.markdown(
                """
                <div class='content-card'>
                    <h3 style='color: #2c3e50; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;'>
                        🚀 <span>Resume Enhancement Suggestions</span>
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )
            with st.spinner("� Generating improvement recommendations..."):
                result = traced_resume_improvements(resume_text, jd_text)
                st.markdown(f"<div class='content-card'>{result}</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
