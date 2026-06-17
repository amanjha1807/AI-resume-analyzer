
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity
print("SCORER LOADED")
print("TfidfVectorizer =", TfidfVectorizer)
from parser import extract_skills
from skills_db import ALL_SKILLS

def get_jd_skills(jd_text):
    """Extract required skills mentioned in the job description."""
    tech, soft = extract_skills(jd_text)
    return set(tech + soft)

def skill_match_score(resume_skills, jd_skills):
    """Score: what % of JD skills appear in resume. Worth 35 pts."""
    if not jd_skills:
        return 0, set(), set()
    resume_set = set(resume_skills)
    matched = resume_set & jd_skills
    missing = jd_skills - resume_set
    score = (len(matched) / len(jd_skills)) * 35
    return round(score, 1), matched, missing

def keyword_density_score(resume_text, jd_text):
    
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1,2))
    try:
        tfidf = vectorizer.fit_transform([resume_text, jd_text])
        sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
        return round(sim * 25, 1)
    except Exception as e:
      print("TFIDF ERROR:", e)
      raise

def experience_score(years):
    """Score based on detected years of experience. Worth 20 pts."""
    if years >= 5:   return 20
    elif years >= 3: return 16
    elif years >= 1: return 12
    elif years > 0:  return 8
    return 4  # fresher — some credit

def education_score(level, jd_text):
    """Compare education level against JD requirements. Worth 10 pts."""
    jd_lower = jd_text.lower()
    level_map = {"PhD": 4, "Masters": 3, "Bachelors": 2, "Not detected": 1}
    resume_level = level_map.get(level, 1)
    required = 2  # default: bachelors
    if "phd" in jd_lower or "doctorate" in jd_lower: required = 4
    elif "master" in jd_lower or "m.tech" in jd_lower: required = 3
    return 10 if resume_level >= required else round((resume_level / required) * 10, 1)

def format_score(resume_text):
    """Check resume formatting quality. Worth 10 pts."""
    score = 0
    checks = {
        "has email":    bool(__import__('re').search(r'[\w.]+@[\w.]+', resume_text)),
        "has phone":    bool(__import__('re').search(r'[\+\d][\d\s\-]{8,}', resume_text)),
        "has linkedin": "linkedin" in resume_text.lower(),
        "good length":  500 < len(resume_text.split()) < 1200,
        "has sections": any(s in resume_text.lower() for s in ["experience","education","skills"]),
    }
    score = sum(2 for v in checks.values() if v)
    return score, checks

def calculate_ats_score(resume_text, jd_text, edu_level, years_exp):
    """Master function: returns full score breakdown dict."""
    r_tech, r_soft = extract_skills(resume_text)
    resume_skills = r_tech + r_soft
    jd_skills = get_jd_skills(jd_text)

    s_skill, matched, missing = skill_match_score(resume_skills, jd_skills)
    s_keyword  = keyword_density_score(resume_text, jd_text)
    s_exp      = experience_score(years_exp)
    s_edu      = education_score(edu_level, jd_text)
    s_format, format_checks = format_score(resume_text)

    total = round(s_skill + s_keyword + s_exp + s_edu + s_format, 1)
    return {
        "total": min(total, 100),
        "breakdown": {
            "Skills match (35)":       s_skill,
            "Keyword density (25)":    s_keyword,
            "Experience (20)":         s_exp,
            "Education (10)":          s_edu,
            "Formatting (10)":         s_format,
        },
        "matched_skills":  sorted(matched),
        "missing_skills":  sorted(missing),
        "resume_skills":   resume_skills,
        "jd_skills":       sorted(jd_skills),
        "format_checks":   format_checks,
    }





def generate_suggestions(score_data):
    """Rule-based improvement suggestions from score breakdown."""
    tips = []
    breakdown = score_data["breakdown"]
    missing   = score_data["missing_skills"]
    checks    = score_data["format_checks"]

    # Skills gap tips
    if missing:
        top_missing = missing[:5]
        tips.append(f"Add these missing skills to your resume: {', '.join(top_missing)}")
    if breakdown["Skills match (35)"] < 20:
        tips.append("Your skills section covers less than 60% of the JD requirements — tailor it specifically for this role.")

    # Keyword tips
    if breakdown["Keyword density (25)"] < 12:
        tips.append("Your resume language doesn't closely mirror the job description. Use exact phrases from the JD where applicable.")

    # Experience tips
    if breakdown["Experience (20)"] < 12:
        tips.append("Add quantified achievements (e.g. 'Improved model accuracy by 15%') to strengthen experience section.")

    # Format tips
    if not checks.get("has email"):
        tips.append("No email detected — ensure your contact info is plain text, not inside an image or table.")
    if not checks.get("has linkedin"):
        tips.append("Add your LinkedIn profile URL — most ATS systems and recruiters expect it.")
    if not checks.get("good length"):
        tips.append("Resume length seems off. Aim for 450–900 words (1 page for freshers, 2 pages for experienced).")
    if not checks.get("has sections"):
        tips.append("Use clear section headings: Experience, Education, Skills — ATS parsers rely on these.")

    # Score-based general tips
    if score_data["total"] < 50:
        tips.append("Overall match is low. Consider rewriting this resume specifically for this job description.")
    elif score_data["total"] < 75:
        tips.append("You're in the average range. Addressing the missing skills above could push you past 75.")
    else:
        tips.append("Strong ATS score! Focus on making your achievements more specific and quantified.")

    return tips


