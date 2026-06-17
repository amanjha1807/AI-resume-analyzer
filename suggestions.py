# Paste suggestions.py code here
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

