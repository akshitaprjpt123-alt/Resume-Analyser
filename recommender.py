# recommender.py

from skills_data import SKILL_SECTORS, COURSES


# -------------------------------------------------
# Recommend Missing Skills
# -------------------------------------------------

def recommend_skills(role, detected_skills):

    if role not in SKILL_SECTORS:
        return []

    all_skills = SKILL_SECTORS[role]

    detected = [skill.lower() for skill in detected_skills]

    recommendations = []

    for skill in all_skills:

        if skill.lower() not in detected:

            recommendations.append(skill)

    return recommendations[:10]


# -------------------------------------------------
# Recommend Courses
# -------------------------------------------------

def recommend_courses(role):

    return COURSES.get(role, [])


# -------------------------------------------------
# Resume Improvement Tips
# -------------------------------------------------

def generate_resume_tips(
        resume_score,
        ats_score,
        detected_skills
):

    tips = []

    # Resume Score

    if resume_score < 40:

        tips.append(
            "Add a professional summary at the top of your resume."
        )

    if resume_score < 60:

        tips.append(
            "Include more technical skills relevant to your target role."
        )

    if resume_score < 75:

        tips.append(
            "Describe your projects with measurable achievements."
        )

    if resume_score < 90:

        tips.append(
            "Add certifications, internships, or achievements to strengthen your resume."
        )

    # ATS Score

    if ats_score < 50:

        tips.append(
            "Use standard section headings like Skills, Education, Projects, and Experience."
        )

    if ats_score < 70:

        tips.append(
            "Increase the number of relevant keywords used throughout the resume."
        )

    if ats_score < 85:

        tips.append(
            "Keep formatting simple and avoid tables, icons, and excessive graphics."
        )

    # Skills

    if len(detected_skills) < 5:

        tips.append(
            "Add more technical skills to improve your profile."
        )

    elif len(detected_skills) < 10:

        tips.append(
            "Include advanced tools and technologies related to your domain."
        )

    # General Tips

    tips.extend([

        "Proofread your resume for spelling and grammar mistakes.",

        "Keep your resume limited to one or two pages.",

        "Use strong action verbs such as Developed, Designed, Built, Implemented, and Optimized.",

        "Include GitHub, LinkedIn, and portfolio links if available."

    ])

    # Remove duplicates

    tips = list(dict.fromkeys(tips))

    return tips


# -------------------------------------------------
# Resume Strength
# -------------------------------------------------

def resume_strength(score):

    if score >= 90:
        return "Excellent"

    elif score >= 80:
        return "Very Good"

    elif score >= 70:
        return "Good"

    elif score >= 60:
        return "Average"

    elif score >= 40:
        return "Needs Improvement"

    return "Poor"


# -------------------------------------------------
# ATS Strength
# -------------------------------------------------

def ats_strength(score):

    if score >= 90:
        return "Highly ATS Friendly"

    elif score >= 75:
        return "ATS Friendly"

    elif score >= 60:
        return "Moderately ATS Friendly"

    elif score >= 40:
        return "Needs ATS Improvements"

    return "Low ATS Compatibility"


# -------------------------------------------------
# Career Suggestions
# -------------------------------------------------

def career_suggestions(role):

    suggestions = {

        "Web Development": [
            "Frontend Developer",
            "Backend Developer",
            "Full Stack Developer"
        ],

        "Data Science": [
            "Data Analyst",
            "Data Scientist",
            "Machine Learning Engineer"
        ],

        "Machine Learning": [
            "AI Engineer",
            "ML Engineer",
            "Computer Vision Engineer"
        ],

        "Android Development": [
            "Android Developer",
            "Mobile Application Developer"
        ],

        "Cloud / DevOps": [
            "Cloud Engineer",
            "DevOps Engineer",
            "Site Reliability Engineer"
        ],

        "Cyber Security": [
            "Security Analyst",
            "Ethical Hacker",
            "Penetration Tester"
        ],

        "Software Engineering": [
            "Software Engineer",
            "Backend Developer",
            "System Engineer"
        ]

    }

    return suggestions.get(role, [])


# -------------------------------------------------
# TEST
# -------------------------------------------------

if __name__ == "__main__":

    print("Recommender Loaded Successfully")