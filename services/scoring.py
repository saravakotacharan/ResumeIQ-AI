
"""
ResumeIQ - ATS Scoring Engine
=============================

Purpose:
    Calculate weighted skill matching, semantic AI matching,
    and the final ATS score.

Original scoring behaviour:
    1. Weighted Skill Score = 70% of Final ATS Score.
    2. Semantic AI Score = 30% of Final ATS Score.
    3. Candidate status is determined using the final ATS score.

Features:
    - Role-specific skill weights.
    - Canonical skill and alias normalization.
    - Direct resume-text skill matching.
    - Matched and missing skill identification.
    - Semantic job-description matching.
    - Final ATS score calculation.
    - Candidate suitability classification.
    - Detailed and explainable score breakdown.

Dependencies:
    config/skills.py
    config/skill_weights.py
    services/skill_extractor.py
    models/embeddings.py
"""

import re
from typing import Any, Dict, List, Optional, Tuple

from config.skills import normalize_skill
from config.skill_weights import get_skill_weights
from services.skill_extractor import get_skill_matches


# ---------------------------------------------------------
# 1. SCORING CONFIGURATION
# ---------------------------------------------------------

WEIGHTED_SKILL_PERCENTAGE = 70.0
SEMANTIC_AI_PERCENTAGE = 30.0

HIGHLY_SUITABLE_THRESHOLD = 80.0
SUITABLE_THRESHOLD = 60.0

MIN_SCORE = 0.0
MAX_SCORE = 100.0


# ---------------------------------------------------------
# 2. INPUT VALIDATION AND NORMALIZATION
# ---------------------------------------------------------

def _clean_skill_list(skills: Optional[List[str]]) -> List[str]:
    """
    Clean a skill list and remove duplicate entries.

    Skill names are normalized to their canonical names
    whenever they exist in the central skill database.

    Unknown custom skills are retained as entered.
    """

    if skills is None:
        return []

    if isinstance(skills, str):
        skills = [skills]

    cleaned_skills = []
    seen = set()

    for skill in skills:

        if not isinstance(skill, str):
            continue

        skill = skill.strip()

        if not skill:
            continue

        canonical = normalize_skill(skill)

        final_skill = canonical if canonical else skill

        key = final_skill.casefold()

        if key not in seen:
            cleaned_skills.append(final_skill)
            seen.add(key)

    return cleaned_skills


def _normalize_score(score: Any) -> float:
    """
    Convert a score into a safe 0-100 floating-point value.
    """

    try:
        score = float(score)
    except (TypeError, ValueError):
        return 0.0

    if not (score == score):  # NaN check
        return 0.0

    return round(
        max(MIN_SCORE, min(MAX_SCORE, score)),
        2
    )


# ---------------------------------------------------------
# 3. SKILL PRESENCE DETECTION
# ---------------------------------------------------------

def _contains_custom_skill(
    resume_text: str,
    skill: str
) -> bool:
    """
    Search for a custom skill directly in resume text.

    Word boundaries help prevent partial matches.

    Example:
        Java should not match JavaScript.
    """

    if not resume_text or not skill:
        return False

    escaped_skill = re.escape(skill.strip())

    escaped_skill = escaped_skill.replace(
        r"\ ",
        r"\s+"
    )

    pattern = (
        r"(?<![A-Za-z0-9])"
        + escaped_skill
        + r"(?![A-Za-z0-9])"
    )

    return bool(
        re.search(
            pattern,
            resume_text,
            flags=re.IGNORECASE
        )
    )


def _get_resume_skill_set(
    found_skills: List[str],
    resume_text: str
) -> set:
    """
    Create a canonical set of skills detected in a resume.

    Also uses the existing skill extractor to identify
    known aliases in the original resume text.
    """

    detected = set()

    for skill in found_skills:

        canonical = normalize_skill(skill)

        detected.add(
            (canonical if canonical else skill).casefold()
        )

    if resume_text:

        for match in get_skill_matches(resume_text):

            skill = match.get("skill")

            if skill:
                detected.add(skill.casefold())

    return detected


def _skill_is_present(
    skill: str,
    detected_skills: set,
    resume_text: str
) -> bool:
    """
    Determine whether a required skill exists in the resume.
    """

    canonical = normalize_skill(skill)

    normalized_skill = (
        canonical if canonical else skill
    )

    if normalized_skill.casefold() in detected_skills:
        return True

    # Direct matching also supports custom skills that are
    # not part of the canonical skill database.
    return _contains_custom_skill(
        resume_text,
        skill
    )


# ---------------------------------------------------------
# 4. WEIGHTED SKILL MATCHING
# ---------------------------------------------------------

def calculate_match(
    found_skills: List[str],
    required_skills: List[str],
    resume_text: str = "",
    selected_domain: Optional[str] = None
) -> Tuple[List[str], List[str], float]:
    """
    Calculate the weighted skill-matching score.

    Original-compatible function signature.

    Args:
        found_skills:
            Skills extracted from the candidate resume.

        required_skills:
            Skills required for the target job.

        resume_text:
            Complete extracted resume text.

        selected_domain:
            Selected job role or domain.

    Returns:
        Tuple containing:
            matched_skills
            missing_skills
            weighted_skill_score

    Formula:
        Weighted Skill Score =
            (Obtained Weight / Total Required Weight) * 100
    """

    found_skills = _clean_skill_list(found_skills)
    required_skills = _clean_skill_list(required_skills)

    resume_text = (
        resume_text
        if isinstance(resume_text, str)
        else ""
    )

    matched_skills = []
    missing_skills = []

    obtained_weight = 0.0
    total_weight = 0.0

    detected_skills = _get_resume_skill_set(
        found_skills,
        resume_text
    )

    # Get role-specific skill importance weights.
    role_weights = {}

    if selected_domain:

        try:
            role_weights = get_skill_weights(
                selected_domain
            )
        except (ValueError, KeyError):
            role_weights = {}

    for skill in required_skills:

        canonical = normalize_skill(skill)

        weight_key = canonical if canonical else skill

        # Preserve the original fallback behaviour:
        # unconfigured skills receive weight 1.
        weight = role_weights.get(
            weight_key,
            1
        )

        try:
            weight = float(weight)
        except (TypeError, ValueError):
            weight = 1.0

        if weight <= 0:
            weight = 1.0

        total_weight += weight

        if _skill_is_present(
            skill,
            detected_skills,
            resume_text
        ):

            matched_skills.append(skill)
            obtained_weight += weight

        else:
            missing_skills.append(skill)

    if total_weight == 0:

        weighted_skill_score = 0.0

    else:

        weighted_skill_score = (
            obtained_weight / total_weight
        ) * 100

    return (
        matched_skills,
        missing_skills,
        round(weighted_skill_score, 2)
    )


# ---------------------------------------------------------
# 5. SEMANTIC AI MATCHING
# ---------------------------------------------------------

def calculate_semantic_match(
    resume_text: str,
    selected_domain: Optional[str],
    required_skills: List[str],
    job_description: str = ""
) -> float:
    """
    Calculate semantic similarity between a resume
    and its target job requirements.

    Original-compatible function signature.

    Target selection:
        1. Use the supplied job description when available.
        2. Otherwise, construct a target from the selected
           role and its required skills.

    The actual similarity calculation is delegated to
    models/embeddings.py.

    Returns:
        Semantic similarity score between 0 and 100.

    Note:
        If the embedding module is unavailable or its
        calculation fails, this function returns 0.0,
        matching the original application's behaviour.
    """

    if not isinstance(resume_text, str):
        return 0.0

    resume_text = resume_text.strip()

    if not resume_text:
        return 0.0

    if not isinstance(job_description, str):
        job_description = ""

    job_description = job_description.strip()

    required_skills = _clean_skill_list(
        required_skills
    )

    # Use the actual job description when HR provides one.
    if job_description:

        target_text = job_description

    else:

        role_name = (
            selected_domain
            if selected_domain
            else "Target Job Role"
        )

        skills_text = ", ".join(required_skills)

        target_text = (
            f"Job Role: {role_name}. "
            f"Required Skills: {skills_text}."
        )

    try:

        # Imported here to avoid loading the embedding model
        # when only weighted skill matching is being tested.
        from models.embeddings import calculate_similarity

        semantic_score = calculate_similarity(
            resume_text,
            target_text
        )

        return _normalize_score(semantic_score)

    except Exception:
        return 0.0


# ---------------------------------------------------------
# 6. FINAL ATS SCORE
# ---------------------------------------------------------

def calculate_final_ats_score(
    weighted_skill_score: float,
    semantic_score: float
) -> float:
    """
    Calculate the final ATS score.

    Original formula:
        Final ATS =
            (Weighted Skill Score * 0.70)
            +
            (Semantic AI Score * 0.30)

    Returns:
        Final ATS score rounded to two decimal places.
    """

    weighted_score = _normalize_score(
        weighted_skill_score
    )

    semantic_score = _normalize_score(
        semantic_score
    )

    final_score = (
        weighted_score
        * (WEIGHTED_SKILL_PERCENTAGE / 100)
    ) + (
        semantic_score
        * (SEMANTIC_AI_PERCENTAGE / 100)
    )

    return round(final_score, 2)


# ---------------------------------------------------------
# 7. CANDIDATE SUITABILITY CLASSIFICATION
# ---------------------------------------------------------

def get_candidate_status(score: float) -> str:
    """
    Classify a candidate using the original ATS thresholds.

    80-100:
        Highly Suitable Candidate

    60-79.99:
        Suitable Candidate

    Below 60:
        Not Suitable Candidate
    """

    score = _normalize_score(score)

    if score >= HIGHLY_SUITABLE_THRESHOLD:

        return "Highly Suitable Candidate"

    elif score >= SUITABLE_THRESHOLD:

        return "Suitable Candidate"

    else:

        return "Not Suitable Candidate"


# ---------------------------------------------------------
# 8. COMPLETE SCORE BREAKDOWN
# ---------------------------------------------------------

def get_score_breakdown(
    weighted_skill_score: float,
    semantic_score: float
) -> Dict[str, Any]:
    """
    Generate an explainable ATS score breakdown.

    Resume completeness is intentionally not included
    in the final ATS formula.
    """

    weighted_score = _normalize_score(
        weighted_skill_score
    )

    semantic_score = _normalize_score(
        semantic_score
    )

    weighted_contribution = round(
        weighted_score * 0.70,
        2
    )

    semantic_contribution = round(
        semantic_score * 0.30,
        2
    )

    final_score = calculate_final_ats_score(
        weighted_score,
        semantic_score
    )

    return {
        "weighted_skill_score": weighted_score,
        "semantic_score": semantic_score,
        "weighted_skill_percentage": WEIGHTED_SKILL_PERCENTAGE,
        "semantic_ai_percentage": SEMANTIC_AI_PERCENTAGE,
        "weighted_contribution": weighted_contribution,
        "semantic_contribution": semantic_contribution,
        "final_ats_score": final_score,
        "candidate_status": get_candidate_status(final_score)
    }


# ---------------------------------------------------------
# 9. COMPLETE RESUME SCORING
# ---------------------------------------------------------

def score_resume(
    found_skills: List[str],
    required_skills: List[str],
    resume_text: str = "",
    selected_domain: Optional[str] = None,
    job_description: str = ""
) -> Dict[str, Any]:
    """
    Run the complete scoring process for one resume.

    Returns a dictionary containing the original score
    fields and additional explainability information.

    Original-compatible result keys:
        matched_skills
        missing_skills
        ats_score
        semantic_score
        final_ats_score
        candidate_status
    """

    matched_skills, missing_skills, ats_score = calculate_match(
        found_skills,
        required_skills,
        resume_text,
        selected_domain
    )

    semantic_score = calculate_semantic_match(
        resume_text,
        selected_domain,
        required_skills,
        job_description
    )

    breakdown = get_score_breakdown(
        ats_score,
        semantic_score
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "ats_score": ats_score,
        "semantic_score": semantic_score,
        "final_ats_score": breakdown["final_ats_score"],
        "candidate_status": breakdown["candidate_status"],
        "score_breakdown": breakdown
    }


# ---------------------------------------------------------
# 10. SCORING ENGINE INFORMATION
# ---------------------------------------------------------

def get_scoring_configuration() -> Dict[str, float]:
    """
    Return the active ATS scoring configuration.
    """

    return {
        "weighted_skill_percentage": WEIGHTED_SKILL_PERCENTAGE,
        "semantic_ai_percentage": SEMANTIC_AI_PERCENTAGE,
        "highly_suitable_threshold": HIGHLY_SUITABLE_THRESHOLD,
        "suitable_threshold": SUITABLE_THRESHOLD
    }
