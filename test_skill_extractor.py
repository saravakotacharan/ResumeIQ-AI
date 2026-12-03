
from services.skill_extractor import (
    extract_skills_from_text,
    get_extraction_summary,
)

resume_text = """
I am a Python Developer with experience in Python,
Java, SQL, HTML, CSS, JavaScript, React, Pandas,
NumPy, Machine Learning, and Scikit-learn.

I have developed web applications and data science
projects using these technologies.
"""

print("\n========== RESUMEIQ SKILL EXTRACTION TEST ==========\n")

print("1. EXTRACTED SKILLS")
print("------------------------------")

skills = extract_skills_from_text(resume_text)

for skill in skills:
    print("-", skill)

print("\nTotal extracted skills:", len(skills))

print("\n2. CATEGORY-WISE SKILLS")
print("------------------------------")

summary = get_extraction_summary(resume_text)

for category, category_skills in summary["categorized_skills"].items():
    print(f"\n{category}:")

    for skill in category_skills:
        print("  -", skill)

print("\n3. FINAL SUMMARY")
print("------------------------------")

print("Total skills:", summary["total_skills"])
print("Categories:", summary["categories"])

print("\n========== TEST COMPLETED ==========\n")
