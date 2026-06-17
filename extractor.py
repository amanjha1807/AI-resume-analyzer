
import re
from pypdf import PdfReader

def extract_text(pdf_file):
    """Extract and clean text from uploaded PDF."""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()

def extract_sections(text):
    """Split resume into named sections using heading patterns."""
    sections = {"experience": "", "education": "", "skills": "", "summary": "", "full": text}
    patterns = {
        "experience": r"(work experience|experience|employment|career)(.*?)(education|skills|projects|$)",
        "education":  r"(education|academic)(.*?)(experience|skills|projects|certifications|$)",
        "skills":     r"(skills|technical skills|core competencies)(.*?)(experience|education|projects|$)",
        "summary":    r"(summary|objective|profile|about)(.*?)(experience|education|skills|$)",
    }
    for section, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            sections[section] = match.group(2).strip()
    return sections

