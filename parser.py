import spacy
import re
from skills_db import ALL_SKILLS, TECHNICAL_SKILLS, SOFT_SKILLS, EDUCATION_KEYWORDS

nlp = spacy.load("en_core_web_sm")


from spacy.matcher import PhraseMatcher
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(skill) for skill in ALL_SKILLS]
matcher.add("SKILLS", patterns)

def extract_skills(text):
    """Return (tech_skills, soft_skills) found in text."""
    doc = nlp(text.lower())
    matches = matcher(doc)
    found = set()
    for _, start, end in matches:
        found.add(doc[start:end].text.lower())
    tech = sorted([s for s in found if s in TECHNICAL_SKILLS])
    soft = sorted([s for s in found if s in SOFT_SKILLS])
    return tech, soft

def extract_entities(text):
    """Extract name, organisations, dates using spaCy NER."""
    doc = nlp(text[:2000])  # NER on first 2000 chars (header area)
    entities = {"name": "", "organisations": [], "dates": []}
    for ent in doc.ents:
        if ent.label_ == "PERSON" and not entities["name"]:
            entities["name"] = ent.text
        elif ent.label_ == "ORG":
            entities["organisations"].append(ent.text)
        elif ent.label_ == "DATE":
            entities["dates"].append(ent.text)
    return entities

def extract_education(text):
    """Detect education level from text."""
    text_lower = text.lower()
    if any(k in text_lower for k in ["phd","doctorate","ph.d"]):
        return "PhD"
    elif any(k in text_lower for k in ["master","m.tech","m.sc","mba","m.e"]):
        return "Masters"
    elif any(k in text_lower for k in ["bachelor","b.tech","b.sc","b.e","undergraduate"]):
        return "Bachelors"
    return "Not detected"

def count_experience_years(text):
    """Estimate years of experience from date ranges in text."""
    # Match patterns like 2019-2022 or 2020 - Present
    pattern = r'(20\d{2})\s*[-–]\s*(20\d{2}|present|current)'
    matches = re.findall(pattern, text, re.IGNORECASE)
    total = 0
    import datetime
    current_year = datetime.datetime.now().year
    for start, end in matches:
        end_year = current_year if end.lower() in ['present','current'] else int(end)
        total += max(0, end_year - int(start))
    return total


