from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def normalize_text(t: str) -> str:
    return " ".join(t.lower().split())

def tfidf_match_score(resume_text: str, jd_text: str) -> float:
    vec = TfidfVectorizer(stop_words="english")
    mat = vec.fit_transform([jd_text, resume_text])
    sim = cosine_similarity(mat[0:1], mat[1:2])[0][0]
    return float(sim)

def requirement_coverage(jd_skills, resume_skills):
    need, have = set(jd_skills), set(resume_skills)
    hit = len(need & have)
    total = len(need)
    return hit, total, hit / total if total else 0.0
