
"""
ResumeIQ - Job Recommendation Engine
=====================================

Purpose:
    Recommends suitable job roles by comparing the skills extracted
    from a resume against the required skills for every configured role.

Original behavior preserved:
    1. Compare resume skills with each job role's required skills.
    2. Calculate the percentage of matched required skills.
    3. Rank job roles from highest to lowest match percentage.

Improvements:
    1. Normalize skill names before comparison.
    2. Handle duplicate skills safely.
    3. Handle empty skill lists safely.
    4. Provide top-role and top-N recommendation helpers.

Important:
    A recommendation score indicates skill overlap only.
    It does not prove actual candidate proficiency or job suitability.
"""

from config.job_domains import (
    get_job_domains,
    get_required_skills
)

from config.skills import normalize_skill


# ============================================================
# SKILL NORMALIZATION
# ============================================================

def _normalize_skill_set(skill_list):
    """
    Convert a list of skill names into a set of canonical skill names.

    Unknown skills are ignored because job-role comparisons use
    the configured canonical skill database.

    Args:
        skill_list (list): Skill names.

    Returns:
        set: Unique normalized skill names.
    """

    normalized_skills = set()

    if not skill_list:
        return normalized_skills

    for skill in skill_list:

        if not isinstance(skill, str):
            continue

        canonical_skill = normalize_skill(skill.strip())

        if canonical_skill:
            normalized_skills.add(canonical_skill)

    return normalized_skills


# ============================================================
# JOB RECOMMENDATIONS
# ============================================================

def get_job_recommendations(found_skills):
    """
    Recommend job roles based on the skills found in a resume.

    This preserves the original ResumeIQ recommendation formula:

        Recommendation Score =
        (Matched Required Skills / Total Required Skills) * 100

    Args:
        found_skills (list):
            Skills extracted from the candidate's resume.

    Returns:
        list:
            A list of (job_role, match_percentage) tuples,
            sorted from highest to lowest score.

    Example:
        [
            ("Data Scientist", 75.0),
            ("Data Analyst", 66.67),
            ("Python Developer", 50.0)
        ]
    """

    resume_skills = _normalize_skill_set(found_skills)

    recommendations = {}

    job_roles = get_job_domains()

    for job_role in job_roles:

        required_skills = get_required_skills(job_role)

        normalized_required_skills = _normalize_skill_set(
            required_skills
        )

        total_required = len(normalized_required_skills)

        if total_required == 0:
            recommendations[job_role] = 0.0
            continue

        matched_count = len(
            resume_skills.intersection(normalized_required_skills)
        )

        recommendation_score = (
            matched_count / total_required
        ) * 100

        recommendations[job_role] = round(
            recommendation_score,
            2
        )

    sorted_jobs = sorted(
        recommendations.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_jobs


# ============================================================
# TOP JOB RECOMMENDATION
# ============================================================

def get_top_recommendation(found_skills):
    """
    Return the highest-ranked job role.

    Args:
        found_skills (list): Resume skills.

    Returns:
        tuple:
            (job_role, match_percentage)

        If no roles are configured:
            ("N/A", 0.0)
    """

    recommendations = get_job_recommendations(found_skills)

    if not recommendations:
        return "N/A", 0.0

    return recommendations[0]


# ============================================================
# TOP-N JOB RECOMMENDATIONS
# ============================================================

def get_top_recommendations(found_skills, limit=3):
    """
    Return the top N job recommendations.

    Args:
        found_skills (list): Resume skills.
        limit (int): Maximum number of roles to return.

    Returns:
        list: Top-ranked job recommendation tuples.
    """

    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer.")

    recommendations = get_job_recommendations(found_skills)

    return recommendations[:limit]


# ============================================================
# RECOMMENDATION SUMMARY
# ============================================================

def get_recommendation_summary(found_skills):
    """
    Generate a structured summary of job recommendations.

    Returns:
        dict:
            total_roles
            top_role
            top_role_score
            top_3_recommendations
            all_recommendations
    """

    recommendations = get_job_recommendations(found_skills)

    if recommendations:
        top_role, top_role_score = recommendations[0]
    else:
        top_role = "N/A"
        top_role_score = 0.0

    return {
        "total_roles": len(recommendations),
        "top_role": top_role,
        "top_role_score": top_role_score,
        "top_3_recommendations": recommendations[:3],
        "all_recommendations": recommendations
    }


# ============================================================
# MODULE INFORMATION
# ============================================================

def get_recommendation_configuration():
    """
    Return basic information about the recommendation engine.
    """

    return {
        "engine_name": "ResumeIQ Job Recommendation Engine",
        "matching_method": "Required Skill Overlap",
        "score_formula": (
            "Matched Required Skills / Total Required Skills * 100"
        ),
        "normalization_enabled": True,
        "ranking_order": "Descending",
        "configured_job_roles": len(get_job_domains())
    }
