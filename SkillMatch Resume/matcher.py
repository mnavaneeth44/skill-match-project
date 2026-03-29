# matcher.py
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils import extract_skills_from_text as utils_extract_skills

# TF-IDF vectorizer (use unigrams and bigrams)
vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)


# --- Helper functions ---

def clean_text(text: str) -> str:
    """
    Lowercase, remove extra spaces and special chars for better similarity.
    """
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)  # collapse whitespace
    text = re.sub(r'[^a-z0-9\s\+\-]', '', text)  # keep letters, digits, +, -
    return text.strip()


def tfidf_similarity(a: str, b: str) -> float:
    """
    Compute TF-IDF cosine similarity between two texts.
    Returns a value in [0, 1].
    """
    if not a or not b or not a.strip() or not b.strip():
        return 0.0

    a_clean = clean_text(a)
    b_clean = clean_text(b)

    X = vectorizer.fit_transform([a_clean, b_clean])
    sim = cosine_similarity(X[0], X[1])[0][0]
    return float(sim)


def compute_final_score(text_sim: float, skill_cov: float,
                        w_text: float = 0.6, w_skill: float = 0.4) -> float:
    """
    Weighted final score based on text similarity and skill coverage.
    Returns percentage in [0, 100].
    """
    score = (w_text * text_sim + w_skill * skill_cov) * 100
    return round(score, 1)


def ats_score(resume_text: str, jd_skills) -> float:
    """
    Simple ATS-friendliness score: fraction of JD skills found in resume text.
    Returns percentage in [0, 100].
    """
    jd_skills = jd_skills or []
    if not jd_skills or not resume_text or not resume_text.strip():
        return 100.0

    resume_text_lower = resume_text.lower()
    matched = sum(1 for s in jd_skills if s.lower() in resume_text_lower)
    return round((matched / len(jd_skills)) * 100, 1)


# --- Main match function ---

def match(resume_text: str, jd_text: str, resume_skills, jd_skills):
    """
    Main matching logic between resume and job description.

    :param resume_text: Full resume text.
    :param jd_text: Full job description text.
    :param resume_skills: List of skills extracted from resume.
    :param jd_skills: List of skills extracted from JD.
    :return: Dict with scores and lists of skills.
    """
    # Guard against None
    resume_skills = resume_skills or []
    jd_skills = jd_skills or []

    # Text similarity (0–1)
    text_sim = tfidf_similarity(resume_text, jd_text)

    # Skill coverage and matched/missing skills
    resume_skills_set = set(s.lower() for s in resume_skills)
    jd_skills_set = set(s.lower() for s in jd_skills)

    matched_skills = sorted(list(resume_skills_set & jd_skills_set))
    missing_skills = sorted(list(jd_skills_set - resume_skills_set))

    skill_cov = (len(matched_skills) / len(jd_skills_set)) if jd_skills_set else 0.0

    # Weighted final score (percentage)
    final_score = compute_final_score(text_sim, skill_cov)

    # ATS-friendly score (percentage)
    ats = ats_score(resume_text, jd_skills)

    return {
        "match_score": final_score,
        "text_similarity": round(text_sim * 100, 1),
        "skill_coverage": round(skill_cov * 100, 1),
        "ats_score": ats,
        "matched_skills": matched_skills,    # ALWAYS a list
        "missing_skills": missing_skills     # ALWAYS a list
    }


# --- Skill helpers used by app.py ---

def extract_skills_from_text(text: str):
    """
    Wrapper so app.py can import `extract_skills_from_text` from matcher.py.
    Internally uses the implementation from utils.py.
    """
    return utils_extract_skills(text)


def get_jd_keywords(jd_text: str):
    """
    Return list of skills/keywords from JD text.
    """
    return extract_skills_from_text(jd_text)
