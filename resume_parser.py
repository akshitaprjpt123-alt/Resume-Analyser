import re
import fitz
import pdfplumber
import spacy
import nltk

from skills_data import SKILL_SECTORS

# ------------------------------
# NLP Setup
# ------------------------------

try:
    nlp = spacy.load("en_core_web_sm")
except Exception:
    import subprocess
    import sys

    subprocess.run(
        [sys.executable, "-m", "spacy", "download", "en_core_web_sm"],
        check=False,
    )

    nlp = spacy.load("en_core_web_sm")

nltk.download("stopwords", quiet=True)


# ------------------------------
# PDF TEXT EXTRACTION
# ------------------------------

def extract_text_from_pdf(uploaded_file):

    text = ""

    # ---------- PyMuPDF ----------
    try:

        uploaded_file.seek(0)

        pdf = fitz.open(
            stream=uploaded_file.read(),
            filetype="pdf"
        )

        for page in pdf:
            text += page.get_text()

        pdf.close()

        if len(text.strip()) > 100:
            return text

    except Exception as e:
        print("PyMuPDF:", e)

    # ---------- pdfplumber ----------
    try:

        uploaded_file.seek(0)

        with pdfplumber.open(uploaded_file) as pdf:

            text = ""

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:
        print("pdfplumber:", e)

    return text


# ------------------------------
# EMAIL
# ------------------------------

def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# ------------------------------
# PHONE
# ------------------------------

def extract_phone(text):

    phone_patterns = [

        r"(\+91[\-\s]?)?[6-9]\d{9}",

        r"(\+91[\-\s]?)?[6-9]\d{4}[\-\s]?\d{5}",

        r"\(\+91\)\s?[6-9]\d{10}",

        r"\+\d{1,3}[\-\s]?\d{8,14}",

        r"\d{10}"

    ]

    for pattern in phone_patterns:

        match = re.search(pattern, text)

        if match:

            phone = re.sub(
                r"[^\d+]",
                "",
                match.group()
            )

            return phone

    return "Not Found"


# ------------------------------
# NAME
# ------------------------------

def extract_name(text):

    lines = [

        line.strip()

        for line in text.splitlines()

        if line.strip()

    ]

    # First 5 lines usually contain the name

    for line in lines[:5]:

        if len(line.split()) <= 4 and not any(
            char.isdigit()
            for char in line
        ):

            doc = nlp(line)

            for ent in doc.ents:

                if ent.label_ == "PERSON":

                    return ent.text.title()

    # Fallback

    doc = nlp(text[:3000])

    for ent in doc.ents:

        if ent.label_ == "PERSON":

            return ent.text.title()

    return "Not Found"


# ------------------------------
# LINKEDIN
# ------------------------------

def extract_linkedin(text):

    pattern = r"(https?://)?(www\.)?linkedin\.com/in/[A-Za-z0-9_-]+"

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    if match:
        return match.group()

    return "Not Found"


# ------------------------------
# GITHUB
# ------------------------------

def extract_github(text):

    pattern = r"(https?://)?(www\.)?github\.com/[A-Za-z0-9_-]+"

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    if match:
        return match.group()

    return "Not Found"


# ------------------------------
# PORTFOLIO
# ------------------------------

def extract_portfolio(text):

    urls = re.findall(
        r"https?://[^\s]+",
        text
    )

    for url in urls:

        if (
            "linkedin" not in url.lower()
            and
            "github" not in url.lower()
        ):

            return url

    return "Not Found"

# ------------------------------
# LOCATION
# ------------------------------

def extract_location(text):

    cities = [

        "Delhi",
        "Mumbai",
        "Pune",
        "Bengaluru",
        "Bangalore",
        "Hyderabad",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
        "Surat",
        "Jaipur",
        "Lucknow",
        "Kanpur",
        "Nagpur",
        "Indore",
        "Bhopal",
        "Patna",
        "Raipur",
        "Noida",
        "Gurgaon",
        "Ghaziabad"

    ]

    for city in cities:

        if city.lower() in text.lower():

            return city

    return "Not Found"


# ------------------------------
# EXPERIENCE
# ------------------------------

def extract_experience(text):

    text_lower = text.lower()

    experience_patterns = [

        r'(\d+)\+?\s*(years?|yrs?)',

        r'(\d+)\+?\s*year',

        r'(\d+)\s*months?'

    ]

    for pattern in experience_patterns:

        match = re.search(pattern, text_lower)

        if match:

            value = int(match.group(1))

            if "month" in match.group():

                if value >= 12:
                    return "Experienced"
                else:
                    return "Fresher"

            if value >= 8:
                return "Expert"

            elif value >= 5:
                return "Senior"

            elif value >= 2:
                return "Experienced"

            else:
                return "Junior"

    if "internship" in text_lower:

        return "Intern"

    if "intern" in text_lower:

        return "Intern"

    return "Fresher"


# ------------------------------
# SKILL EXTRACTION
# ------------------------------

def extract_skills(text):

    text = text.lower()

    text = re.sub(

        r"[^a-z0-9#+.\s]",

        " ",

        text

    )

    replacements = {

        "reactjs": "react",
        "react js": "react",

        "nodejs": "node.js",
        "node js": "node.js",

        "next js": "next.js",

        "tailwind": "tailwind css",

        "mongo": "mongodb",

        "postgres": "postgresql",

        "machine-learning": "machine learning",

        "deep-learning": "deep learning",

        "scikit learn": "scikit-learn",

        "cplusplus": "c++",

        "c plus plus": "c++"

    }

    for old, new in replacements.items():

        text = text.replace(old, new)

    matched = {}

    for sector, skill_list in SKILL_SECTORS.items():

        found = []

        for skill in skill_list:

            pattern = r"\b" + re.escape(skill.lower()) + r"\b"

            if re.search(pattern, text):

                found.append(skill)

        if found:

            matched[sector] = sorted(list(set(found)))

    return matched


# ------------------------------
# ROLE PREDICTION
# ------------------------------

def predict_role(matched_skills):

    if not matched_skills:

        return "Not Determined", []

    scores = {}

    for role, skills in matched_skills.items():

        scores[role] = len(skills)

    best_role = max(

        scores,

        key=scores.get

    )

    return best_role, matched_skills[best_role]


# ------------------------------
# ALL SKILLS
# ------------------------------

def get_all_detected_skills(matched_skills):

    skills = []

    for values in matched_skills.values():

        skills.extend(values)

    return sorted(list(set(skills)))

# ------------------------------
# EDUCATION
# ------------------------------

def extract_education(text):

    education_keywords = [

        "b.tech",
        "btech",
        "b.e",
        "be",
        "m.tech",
        "mtech",
        "bca",
        "mca",
        "bsc",
        "msc",
        "phd",
        "diploma",
        "bachelor",
        "master",
        "college",
        "university"

    ]

    found = []

    text_lower = text.lower()

    for keyword in education_keywords:

        if keyword in text_lower:

            found.append(keyword.upper())

    return sorted(list(set(found)))


# ------------------------------
# PROJECTS
# ------------------------------

def extract_projects(text):

    project_keywords = [

        "project",
        "projects",
        "developed",
        "built",
        "implemented",
        "designed",
        "created"

    ]

    count = 0

    text_lower = text.lower()

    for keyword in project_keywords:

        count += text_lower.count(keyword)

    return count


# ------------------------------
# CERTIFICATIONS
# ------------------------------

def extract_certifications(text):

    certification_keywords = [

        "certificate",
        "certification",
        "coursera",
        "udemy",
        "nptel",
        "aws",
        "google",
        "microsoft",
        "oracle",
        "ibm"

    ]

    found = []

    text_lower = text.lower()

    for keyword in certification_keywords:

        if keyword in text_lower:

            found.append(keyword.title())

    return sorted(list(set(found)))


# ------------------------------
# SUMMARY
# ------------------------------

def has_summary(text):

    sections = [

        "summary",
        "objective",
        "profile"

    ]

    text_lower = text.lower()

    return any(section in text_lower for section in sections)


# ------------------------------
# COMPLETE PARSER
# ------------------------------

def parse_resume(uploaded_file):

    text = extract_text_from_pdf(uploaded_file)

    matched_skills = extract_skills(text)

    role, role_skills = predict_role(matched_skills)

    return {

        "text": text,

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "linkedin": extract_linkedin(text),

        "github": extract_github(text),

        "portfolio": extract_portfolio(text),

        "location": extract_location(text),

        "experience": extract_experience(text),

        "education": extract_education(text),

        "projects": extract_projects(text),

        "certifications": extract_certifications(text),

        "has_summary": has_summary(text),

        "matched_skills": matched_skills,

        "all_skills": get_all_detected_skills(matched_skills),

        "predicted_role": role,

        "role_skills": role_skills

    }


# ------------------------------
# TEST MODE
# ------------------------------

if __name__ == "__main__":

    print("Resume Parser Loaded Successfully.")