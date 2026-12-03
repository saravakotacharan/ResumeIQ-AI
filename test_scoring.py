
from services.scoring import (
    calculate_match,
    calculate_final_ats_score,
    get_candidate_status,
    get_score_breakdown,
    get_scoring_configuration,
)

print("\n========== RESUMEIQ SCORING TEST ==========\n")

# Sample candidate skills
found_skills = [
    "Python",
    "SQL",
    "Pandas",
    "NumPy",
    "Machine Learning",
]

# Sample job requirements
required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
]

selected_domain = "Data Scientist"

# 1. Weighted skill matching
matched, missing, weighted_score = calculate_match(
    found_skills,
    required_skills,
    "",
    selected_domain
)

print("1. WEIGHTED SKILL MATCHING")
print("------------------------------")
print("Matched skills:", matched)
print("Missing skills:", missing)
print("Weighted skill score:", weighted_score)

# 2. Final ATS calculation
semantic_score = 70.0

final_score = calculate_final_ats_score(
    weighted_score,
    semantic_score
)

print("\n2. FINAL ATS SCORE")
print("------------------------------")
print("Weighted skill score:", weighted_score)
print("Semantic AI score:", semantic_score)
print("Final ATS score:", final_score)

# 3. Candidate classification
print("\n3. CANDIDATE CLASSIFICATION")
print("------------------------------")
print("Candidate status:", get_candidate_status(final_score))

# 4. Score breakdown
print("\n4. SCORE BREAKDOWN")
print("------------------------------")

breakdown = get_score_breakdown(
    weighted_score,
    semantic_score
)

for key, value in breakdown.items():
    print(f"{key}: {value}")

# 5. Configuration
print("\n5. SCORING CONFIGURATION")
print("------------------------------")

for key, value in get_scoring_configuration().items():
    print(f"{key}: {value}")

print("\n========== TEST COMPLETED ==========\n")
