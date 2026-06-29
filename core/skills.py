DEFAULT_SKILLS = ["python", "java", "sql", "aws", "docker", "kubernetes", "communication", "leadership"]

def normalize_text(t: str) -> str:
    return " ".join(t.lower().split())

def extract_skills(text: str, extra_skills):
    bucket = set(s.strip().lower() for s in DEFAULT_SKILLS + extra_skills if s.strip())
    t = normalize_text(text)
    return [skill for skill in sorted(bucket) if skill in t]
