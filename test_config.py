
from config.job_domains import job_domains
from config.skills import ALL_SKILLS, normalize_skill
from config.skill_weights import (
    SKILL_WEIGHTS,
    validate_skill_weights
)

print("\n========== RESUMEIQ CONFIGURATION CHECK ==========\n")

# 1. JOB ROLE CHECK
job_roles = set(job_domains.keys())
weighted_roles = set(SKILL_WEIGHTS.keys())

missing_roles = sorted(job_roles - weighted_roles)
extra_roles = sorted(weighted_roles - job_roles)

print("1. JOB ROLE CHECK")
print("------------------------------")
print("Total job roles:", len(job_roles))
print("Configured weight roles:", len(weighted_roles))
print("Matching roles:", len(job_roles & weighted_roles))
print("Missing roles:", len(missing_roles))
print("Extra roles:", len(extra_roles))

if missing_roles:
    print("\nMissing roles:")
    for role in missing_roles:
        print("-", role)

if extra_roles:
    print("\nExtra roles:")
    for role in extra_roles:
        print("-", role)

# 2. REQUIRED SKILL CHECK
missing_skills = []

for role, required_skills in job_domains.items():
    for skill in required_skills:
        if normalize_skill(skill) is None:
            missing_skills.append((role, skill))

print("\n\n2. REQUIRED SKILL CHECK")
print("------------------------------")
print("Total canonical skills:", len(ALL_SKILLS))
print("Missing required skill occurrences:", len(missing_skills))

if missing_skills:
    for role, skill in missing_skills:
        print(f"- {role}: {skill}")
else:
    print("All required skills are recognized.")

# 3. WEIGHT CONFIGURATION CHECK
missing_weight_skills = []

for role, required_skills in job_domains.items():
    configured_skills = SKILL_WEIGHTS.get(role, {})

    for skill in required_skills:
        canonical = normalize_skill(skill)

        if canonical not in configured_skills:
            missing_weight_skills.append((role, skill))

print("\n\n3. WEIGHT COVERAGE CHECK")
print("------------------------------")
print("Missing role-skill weights:", len(missing_weight_skills))

if missing_weight_skills:
    for role, skill in missing_weight_skills:
        print(f"- {role}: {skill}")
else:
    print("Every required skill has a configured weight.")

# 4. WEIGHT VALIDATION
print("\n\n4. WEIGHT VALIDATION")
print("------------------------------")

is_valid, errors = validate_skill_weights()

if is_valid:
    print("All weight configurations are valid.")
else:
    for error in errors:
        print("-", error)

# 5. FINAL SUMMARY
print("\n\n5. FINAL SUMMARY")
print("------------------------------")

print("Job roles:", len(job_roles))
print("Weight configurations:", len(weighted_roles))
print("Missing roles:", len(missing_roles))
print("Extra roles:", len(extra_roles))
print("Canonical skills:", len(ALL_SKILLS))
print("Missing required skills:", len(missing_skills))
print("Missing role-skill weights:", len(missing_weight_skills))

passed = (
    not missing_roles
    and not extra_roles
    and not missing_skills
    and not missing_weight_skills
    and is_valid
)

if passed:
    print("\nCONFIGURATION CHECK PASSED")
else:
    print("\nCONFIGURATION NEEDS CORRECTIONS")

print("\n========== CHECK COMPLETED ==========\n")
