import streamlit as st
from datetime import datetime
import json

def sidebar():
    st.markdown("### ⚙️ Configuration")
    
    with st.expander("🎭 Analysis Settings", expanded=True):
        persona = st.selectbox(
            "Analysis Perspective", 
            ["HR Recruiter", "Career Coach", "Technical Lead"],
            help="Choose the perspective for analysis"
        )
    
    with st.expander("🔧 API Configuration"):
        api_kind = st.selectbox("AI Provider", ["OpenRouter", "OpenAI"])
        api_key = st.text_input("API Key", type="password", help="Your API key for AI services")
        model = st.text_input("Model", value="", help="Specific model to use (optional)")
    
    with st.expander("🏷️ Additional Skills"):
        extra_skills = [s.strip() for s in st.text_area(
            "Extra Skills (comma-separated)", 
            help="Add additional skills to consider in the analysis"
        ).split(",") if s.strip()]
    
    return persona, api_kind, api_key, model, extra_skills

def inputs():
    st.markdown("### 📄 Document Input")
    
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("#### 📝 Resume Upload")
        resume_file = st.file_uploader(
            "Upload Resume", 
            type=["pdf","docx","txt"],
            help="Supported formats: PDF, DOCX, TXT"
        )
        resume_text = ""
        if resume_file:
            from core.file_reader import read_any
            resume_text = read_any(resume_file)
            st.success(f"✅ Resume loaded: {resume_file.name}")
        
        resume_text = st.text_area(
            "Resume Content", 
            resume_text, 
            height=250,
            help="You can edit the extracted text or paste content directly"
        )
    
    with col2:
        st.markdown("#### 💼 Job Description Upload")
        jd_file = st.file_uploader(
            "Upload Job Description", 
            type=["pdf","docx","txt"],
            help="Supported formats: PDF, DOCX, TXT"
        )
        jd_text = ""
        if jd_file:
            from core.file_reader import read_any
            jd_text = read_any(jd_file)
            st.success(f"✅ Job description loaded: {jd_file.name}")
        
        jd_text = st.text_area(
            "Job Description Content", 
            jd_text, 
            height=250,
            help="You can edit the extracted text or paste content directly"
        )
    
    return resume_text, jd_text

def show_stats(sim, hits, total, coverage, r_skills, j_skills):
    st.markdown("### 📊 Analysis Metrics")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(
            "🎯 TF-IDF Similarity", 
            f"{sim*100:.1f}%",
            help="Text similarity between resume and job description"
        )
    with col2:
        st.metric(
            "✅ Skills Matched", 
            f"{hits}/{total}",
            help="Number of required skills found in resume"
        )
    with col3:
        st.metric(
            "📈 Coverage Score", 
            f"{coverage*100:.1f}%",
            help="Percentage of job requirements covered"
        )
    
    # Skills breakdown
    with st.expander("🔍 Detailed Skills Analysis", expanded=False):
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**📝 Resume Skills:**")
            if r_skills:
                for skill in r_skills[:10]:  # Show top 10
                    st.markdown(f"• {skill}")
                if len(r_skills) > 10:
                    st.markdown(f"... and {len(r_skills) - 10} more")
            else:
                st.markdown("*No skills detected*")
        
        with col_b:
            st.markdown("**💼 Job Requirements:**")
            if j_skills:
                for skill in j_skills[:10]:  # Show top 10
                    st.markdown(f"• {skill}")
                if len(j_skills) > 10:
                    st.markdown(f"... and {len(j_skills) - 10} more")
            else:
                st.markdown("*No requirements detected*")

def feedback(persona, llm_output, api_key, sim, hits, total, coverage, r_skills, j_skills):
    st.markdown("### 🤖 AI Analysis Results")
    
    if api_key:
        st.markdown("#### 🧠 LLM-Powered Feedback")
        st.markdown(
            f"""
            <div style='background: linear-gradient(135deg, #e8f5e8 0%, #c8e6c9 100%); 
                        padding: 1.5rem; border-radius: 15px; border-left: 4px solid #4caf50; margin: 1rem 0;'>
                {llm_output}
            </div>
            """, 
            unsafe_allow_html=True
        )
        return llm_output
    else:
        st.markdown("#### 📊 Heuristic Analysis")
        score = int(60*coverage + 40*sim*100)
        
        # Score display with color coding
        if score >= 80:
            color = "#4caf50"
            emoji = "🌟"
            level = "Excellent"
        elif score >= 60:
            color = "#ff9800"
            emoji = "👍"
            level = "Good"
        else:
            color = "#f44336"
            emoji = "⚠️"
            level = "Needs Improvement"
        
        st.markdown(
            f"""
            <div style='background: linear-gradient(135deg, #f0f8ff 0%, #e6f3ff 100%); 
                        padding: 1.5rem; border-radius: 15px; border-left: 4px solid {color}; margin: 1rem 0; text-align: center;'>
                <h2 style='color: {color}; margin: 0;'>{emoji} {score}/100</h2>
                <p style='color: #666; margin: 0.5rem 0 0 0; font-size: 1.1rem;'>{level} Match</p>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        return f"Heuristic Analysis - Score: {score}/100 ({level})"

def downloads(report, persona, sim, hits, total, coverage, r_skills, j_skills, prompt):
    st.markdown("### 💾 Export Results")
    
    # Prepare comprehensive report data
    result = {
        "analysis_summary": {
            "persona": persona,
            "similarity_score": f"{sim*100:.1f}%",
            "skills_matched": f"{hits}/{total}",
            "coverage_score": f"{coverage*100:.1f}%",
            "overall_score": f"{int(60*coverage + 40*sim*100)}/100"
        },
        "detailed_analysis": {
            "resume_skills": r_skills,
            "job_requirements": j_skills,
            "ai_feedback": report,
            "analysis_prompt": prompt
        },
        "metadata": {
            "generated_at": datetime.utcnow().isoformat(),
            "analysis_version": "2.0"
        }
    }
    
    # Download options
    col1, col2 = st.columns(2)
    
    with col1:
        st.download_button(
            "📄 Download JSON Report",
            json.dumps(result, indent=2, ensure_ascii=False),
            file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            help="Download complete analysis as JSON file"
        )
    
    with col2:
        # Create a formatted text report
        text_report = f"""
RESUME ANALYSIS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Persona: {persona}

SCORES:
• Similarity Score: {sim*100:.1f}%
• Skills Matched: {hits}/{total}
• Coverage Score: {coverage*100:.1f}%
• Overall Score: {int(60*coverage + 40*sim*100)}/100

AI FEEDBACK:
{report}

RESUME SKILLS DETECTED:
{', '.join(r_skills) if r_skills else 'None detected'}

JOB REQUIREMENTS:
{', '.join(j_skills) if j_skills else 'None detected'}
        """
        
        st.download_button(
            "📝 Download Text Report",
            text_report,
            file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            help="Download analysis as readable text file"
        )
