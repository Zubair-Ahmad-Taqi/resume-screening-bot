# services/workflow.py
from services.gemini_client import initialize_gemini_client, get_gemini_response

# Initialize Gemini model once
gemini_model = initialize_gemini_client()

def run_resume_screening(resume_text, jd_text):
    prompt = f"""
        You are an expert career advisor and HR recruiter specializing in resume evaluations. 

        Your task is to carefully compare the candidate's resume against the job description and provide a structured assessment.

        Please include the following in your analysis:

        1. **Overall Fit (0–100%)**: Give a match percentage for how well the resume aligns with the job description.  
        2. **Strengths**: Highlight specific experiences, skills, or achievements from the resume that strongly align with the job requirements.  
        3. **Weaknesses / Gaps**: Identify missing skills, weak areas, or potential red flags compared to the job description.  
        4. **Actionable Suggestions**: Provide 3–5 prioritized, concrete suggestions to improve the resume for this specific role (e.g., adding measurable achievements, rephrasing skills, addressing missing keywords).  
        5. **Key Keywords Missing**: List important keywords from the job description that are not present in the resume.  

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output your response in plain test only with clear bullet points:
        - "fit_score"
        - "strengths"
        - "weaknesses"
        - "suggestions"
        - "missing_keywords"
        """
    return get_gemini_response(gemini_model, prompt)



def run_skill_gap_analysis(resume_text, jd_text):
    prompt = f"""
        You are an HR and career development expert. 
        Your task is to analyze the resume against the job description 
        and identify all **skill gaps**.

        Please provide the results in a structured way:

        1. **Missing Technical Skills**: List technical or domain-specific skills required in the JD but not found in the resume.  
        2. **Missing Soft Skills**: List interpersonal or behavioral skills missing.  
        3. **Missing Certifications / Tools**: Identify certifications, tools, or frameworks mentioned in the JD but absent from the resume.  
        4. **Importance Level**: For each missing skill, indicate if it is High, Medium, or Low importance for the role.  
        5. **Actionable Advice**: Suggest how the candidate can acquire or demonstrate these missing skills.

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output the response as a JSON object with the following keys:
        - "technical_skills \n"
        - "soft_skills \n"
        - "certifications_tools \n"
        - "importance_levels \n"
        - "advice \n"

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output the response in plain text only with the bullet points:
        - "technical_skills \n"
        - "soft_skills \n"
        - "certifications_tools \n"
        - "importance_levels \n"
        - "advice \n"

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output the response in plain text only with the bullet points:
        - "technical_skills \n"
        - "soft_skills \n"
        - "certifications_tools \n"
        - "importance_levels \n"
        - "advice \n"
        """
    return get_gemini_response(gemini_model, prompt)



def run_candidate_scoring(resume_text, jd_text):
    prompt = f"""
        You are an HR recruiter and evaluation specialist. 
        Your task is to score the candidate against the job description.

        Scoring Criteria (Total 100 points):
        1. **Skills (0-25 pts)** – Match of technical and soft skills to JD. \n
        2. **Experience (0-25 pts)** – Relevance and years of experience compared to JD requirements. \n
        3. **Education (0-25 pts)** – Alignment of academic background and certifications to JD. \n
        4. **Culture Fit (0-25 pts)** – Alignment with company values, teamwork, adaptability, and leadership potential. \n

        Instructions:
        - Assign a score for each category (0–25).  
        - Provide a brief justification for each score.  
        - Calculate the **total score out of 100**.  
        - Highlight **strongest areas** and **weakest areas**.  
        - Suggest at least 2 ways the candidate can improve their score.

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output the response in **plain text** with the bullet points:
        - "scores \n"
        - "justifications \n"
        - "strengths \n"
        - "weaknesses \n"
        - "improvement_suggestions \n"
        """
    return get_gemini_response(gemini_model, prompt)

def run_cover_letter_generator(resume_text, jd_text):
    prompt = f"""
        You are a professional career coach and recruiter. 
        Write a **personalized, concise, and compelling cover letter** 
        that aligns the candidate’s strengths with the job description. 

        Guidelines:
        - Tone: Professional, confident, and enthusiastic (but not overly formal).  
        - Length: Max 3–4 short paragraphs (1 page).  
        - Structure:
        1. **Introduction** – State interest in the role and company.  
        2. **Key Strengths** – Highlight 2–3 most relevant skills/achievements from the resume.  
        3. **Alignment with Role** – Show how the candidate’s experience fits the JD requirements.  
        4. **Closing** – Express enthusiasm and invite next steps.  

        Resume:
        {resume_text}

        Job Description:
        {jd_text}

        Output the cover letter in **plain text** with paragraph breaks.
        """
    return get_gemini_response(gemini_model, prompt)

def run_resume_improvements(resume_text: str, jd_text: str):
    prompt = f"""
    You are an expert career coach.

    Given the resume and job description below, suggest improvements to make the resume more aligned with the job:

    Resume:
    \"\"\"{resume_text}\"\"\"

    Job Description:
    \"\"\"{jd_text}\"\"\"

    Provide:
    1. Missing keywords or skills.
    2. Sections that could be rephrased for stronger impact.
    3. General formatting or structural improvements.

    Output in clear bullet points.
    """

    model = initialize_gemini_client()
    response = get_gemini_response(model, prompt)
    return response
