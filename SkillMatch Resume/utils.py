# utils.py
from fpdf import FPDF
import re


# ---------- Helpers ----------

def _to_latin1(text: str) -> str:
    """
    Convert text to Latin-1 (ISO-8859-1), replacing characters
    that cannot be encoded with a placeholder ('?').
    This avoids FPDF 'latin-1' codec errors.
    """
    if not text:
        return ""
    return text.encode("latin-1", "replace").decode("latin-1")


# ---------- Main PDF builder ----------

def create_updated_resume_pdf(original_text, matched_skills, jd_keywords, filename):
    """
    Create a PDF with:
    - Page 1: Original resume text (clean, simple formatting)
    - Page 2: Skill Match Report (matched + suggested keywords)
    """
    matched_skills = matched_skills or []
    jd_keywords = jd_keywords or []

    matched_skills = [str(s) for s in matched_skills]
    jd_keywords = [str(s) for s in jd_keywords]

    original_text_safe = _to_latin1(original_text or "")
    matched_text_safe = _to_latin1(", ".join(matched_skills) if matched_skills else "None")
    jd_text_safe = _to_latin1(", ".join(jd_keywords) if jd_keywords else "None")

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # ---------- PAGE 1: RESUME ----------
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Updated Resume", ln=True, align="C")
    pdf.ln(5)

    pdf.set_font("Arial", "", 11)

    # Keep line breaks from original text
    for line in original_text_safe.splitlines():
        if line.strip():
            pdf.multi_cell(0, 6, line)
        else:
            pdf.ln(3)

    # ---------- PAGE 2: SKILL MATCH REPORT ----------
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Skill Match Report", ln=True, align="C")
    pdf.ln(8)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Matched Keywords (from Job Description):", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 6, matched_text_safe)
    pdf.ln(6)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Suggested Keywords to Include:", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 6, jd_text_safe)

    pdf.output(filename)
    return filename


# ---------- Skills extraction ----------

def extract_skills_from_text(text: str):
    """
    Extract known skills from free text using a simple keyword list.
    """
    skills_db = [
        "python", "java", "c++", "javascript", "html", "css", "sql",
        "flask", "fastapi", "machine learning", "deep learning",
        "pytorch", "tensorflow", "excel", "git", "github", "nlp", "pandas",
        "numpy", "keras", "scikit-learn", "react", "docker", "linux"
    ]

    if not text:
        return []

    text_lower = text.lower()

    # Match even multi-word skills by substring
    found_skills = [skill for skill in skills_db if skill.lower() in text_lower]

    # Remove duplicates and sort
    return sorted(set(found_skills))
