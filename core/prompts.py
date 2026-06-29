PERSONAS = {
    "HR Recruiter": {"tone": "professional", "goals": ["Screen for qualifications", "Highlight gaps"]},
    "Career Coach": {"tone": "supportive", "goals": ["Tailor resume", "Suggest improvements"]},
    "Technical Lead": {"tone": "technical", "goals": ["Check depth", "Suggest interview tasks"]},
}

BASE_SYSTEM_PROMPT = "You are a resume screening assistant. Provide structured, skimmable feedback."

FEEDBACK_TEMPLATE = """
[Persona]
- Role: {persona}
- Tone: {tone}
- Goals: {goals}

[Inputs]
- JD:\n{jd}
- Resume:\n{resume}
"""

def build_prompt(persona, jd, resume):
    p = PERSONAS.get(persona, PERSONAS["HR Recruiter"])
    return FEEDBACK_TEMPLATE.format(persona=persona, tone=p["tone"], goals=", ".join(p["goals"]), jd=jd, resume=resume)
