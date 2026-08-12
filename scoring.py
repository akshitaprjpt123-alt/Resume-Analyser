# scoring.py

import re

# ----------------------------------------------------
# Resume Score (0-100)
# ----------------------------------------------------

def calculate_resume_score(
    text,
    skills,
    phone,
    email,
    linkedin,
    github
):

    score = 0

    text = text.lower()

    # -----------------------------
    # Contact Information (20)
    # -----------------------------

    if email != "Not Found":
        score += 5

    if phone != "Not Found":
        score += 5

    if linkedin != "Not Found":
        score += 5

    if github != "Not Found":
        score += 5

    # -----------------------------
    # Skills (25)
    # -----------------------------

    skill_score = min(len(skills), 25)

    score += skill_score

    # -----------------------------
    # Education (10)
    # -----------------------------

    education_keywords = [
        "b.tech",
        "btech",
        "b.e",
        "be",
        "m.tech",
        "mtech",
        "bachelor",
        "master",
        "university",
        "college",
        "degree"
    ]

    if any(word in text for word in education_keywords):
        score += 10

    # -----------------------------
    # Projects (10)
    # -----------------------------

    if "project" in text:
        score += 10

    # -----------------------------
    # Experience (10)
    # -----------------------------

    experience_keywords = [
        "experience",
        "intern",
        "internship",
        "worked",
        "developer"
    ]

    if any(word in text for word in experience_keywords):
        score += 10

    # -----------------------------
    # Certifications (10)
    # -----------------------------

    certification_keywords = [
        "certificate",
        "certification",
        "coursera",
        "udemy",
        "nptel",
        "aws",
        "google"
    ]

    if any(word in text for word in certification_keywords):
        score += 10

    # -----------------------------
    # Summary / Objective (5)
    # -----------------------------

    if "summary" in text or "objective" in text:
        score += 5

    # -----------------------------
    # Achievements (5)
    # -----------------------------

    if "achievement" in text or "award" in text:
        score += 5

    # -----------------------------
    # Limit Score
    # -----------------------------

    return min(score, 100)


# ----------------------------------------------------
# ATS Score (0-100)
# ----------------------------------------------------

def calculate_ats_score(text, skills):

    score = 0

    text = text.lower()

    # Resume Length
    words = len(text.split())

    if words >= 300:
        score += 15
    elif words >= 200:
        score += 10
    elif words >= 100:
        score += 5

    # Skills
    score += min(len(skills) * 2, 30)

    # ATS Sections

    ats_sections = [

        "education",

        "experience",

        "skills",

        "projects",

        "certifications",

        "summary"

    ]

    for section in ats_sections:

        if section in text:

            score += 5

    # Action Verbs

    action_words = [

        "developed",

        "created",

        "implemented",

        "designed",

        "managed",

        "optimized",

        "built",

        "led"

    ]

    for word in action_words:

        if word in text:

            score += 2

    # Formatting

    if len(text.split("\n")) > 20:
        score += 10

    return min(score, 100)


# ----------------------------------------------------
# Resume Grade
# ----------------------------------------------------

def get_resume_grade(score):

    if score >= 90:
        return "A+"

    elif score >= 80:
        return "A"

    elif score >= 70:
        return "B"

    elif score >= 60:
        return "C"

    elif score >= 50:
        return "D"

    return "F"


# ----------------------------------------------------
# ATS Rating
# ----------------------------------------------------

def get_ats_rating(score):

    if score >= 90:
        return "Excellent"

    elif score >= 75:
        return "Good"

    elif score >= 60:
        return "Average"

    elif score >= 40:
        return "Needs Improvement"

    return "Poor"