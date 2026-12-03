
"""
ResumeIQ - Skill Extractor
==========================

Purpose:
    Identify technical and professional skills mentioned
    in extracted resume text.

Features:
    1. Uses the central 478-skill database.
    2. Recognizes canonical skill names.
    3. Recognizes skill aliases.
    4. Avoids duplicate skill results.
    5. Uses word boundaries to reduce false matches.
    6. Handles special skill names such as C++, C# and Node.js.
    7. Provides detailed skill match information.
    8. Supports category-based skill extraction.

Dependencies:
    Python standard library
    config/skills.py
"""

import re
from typing import Any, Dict, List, Optional, Set, Tuple

from config.skills import (
    ALL_SKILLS,
    SKILL_ALIASES,
    SKILL_CATEGORIES,
    normalize_skill,
)


# ---------------------------------------------------------
# 1. SHORT AND AMBIGUOUS SKILL HANDLING
# ---------------------------------------------------------

# These skills are too short to match safely in every context.
# They are matched only when programming-related context exists.

SHORT_SKILLS = {
    "C",
    "R",
}

SHORT_SKILL_CONTEXT = {
    "programming",
    "programming language",
    "language",
    "developer",
    "development",
    "coding",
    "software",
    "programmer",
    "proficiency",
    "proficient",
    "experience",
    "projects",
    "project",
    "skills",
}


# ---------------------------------------------------------
# 2. TEXT NORMALIZATION
# ---------------------------------------------------------

def clean_resume_text(text: str) -> str:
    """
    Clean resume text before skill extraction.

    Operations:
        - Convert input to string.
        - Normalize line endings.
        - Remove null characters.
        - Normalize repeated spaces.
        - Preserve meaningful line breaks.

    Args:
        text: Extracted resume text.

    Returns:
        str: Cleaned resume text.
    """

    if text is None:
        return ""

    text = str(text)

    text = text.replace("\x00", "")
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# ---------------------------------------------------------
# 3. SKILL PATTERN GENERATION
# ---------------------------------------------------------

def _create_skill_pattern(skill_name: str) -> re.Pattern:
    """
    Create a regular expression for a skill name.

    Word-boundary-style lookarounds prevent a skill such
    as Java from matching inside JavaScript.

    Args:
        skill_name: Skill or alias to search for.

    Returns:
        Compiled regular expression.
    """

    escaped_name = re.escape(skill_name.strip())

    escaped_name = escaped_name.replace(r"\ ", r"\s+")

    pattern = (
        r"(?<![A-Za-z0-9])"
        + escaped_name
        + r"(?![A-Za-z0-9])"
    )

    return re.compile(
        pattern,
        flags=re.IGNORECASE
    )


def _build_skill_patterns() -> List[Tuple[str, str, re.Pattern]]:
    """
    Build searchable patterns for canonical skills and aliases.

    Returns:
        List of tuples:
            (search_term, canonical_skill, compiled_pattern)
    """

    pattern_entries = {}

    # Add all canonical skills.
    for skill in ALL_SKILLS:

        canonical = normalize_skill(skill)

        if canonical is None:
            continue

        pattern_entries[
            (skill.lower(), canonical)
        ] = skill

    # Add all known aliases.
    for alias, canonical_name in SKILL_ALIASES.items():

        canonical = normalize_skill(canonical_name)

        if canonical is None:
            continue

        if not isinstance(alias, str) or not alias.strip():
            continue

        pattern_entries[
            (alias.lower(), canonical)
        ] = alias.strip()

    patterns = []

    for (_, canonical), search_term in pattern_entries.items():

        patterns.append(
            (
                search_term,
                canonical,
                _create_skill_pattern(search_term)
            )
        )

    # Longer phrases are checked first.
    patterns.sort(
        key=lambda item: len(item[0]),
        reverse=True
    )

    return patterns


# Create the patterns once when this module is imported.
SKILL_PATTERNS = _build_skill_patterns()


# ---------------------------------------------------------
# 4. SHORT SKILL CONTEXT CHECK
# ---------------------------------------------------------

def _has_short_skill_context(
    text: str,
    match_start: int,
    match_end: int
) -> bool:
    """
    Check whether a short skill such as C or R appears
    in a programming-related context.

    This reduces accidental matches in ordinary sentences.
    """

    start = max(0, match_start - 80)
    end = min(len(text), match_end + 80)

    surrounding_text = text[start:end].lower()

    return any(
        context in surrounding_text
        for context in SHORT_SKILL_CONTEXT
    )


# ---------------------------------------------------------
# 5. MAIN SKILL EXTRACTION
# ---------------------------------------------------------

def get_skill_matches(
    resume_text: str
) -> List[Dict[str, Any]]:
    """
    Identify skills and their matching text in a resume.

    Args:
        resume_text: Extracted resume text.

    Returns:
        List of dictionaries containing:
            - skill
            - matched_text
            - start
            - end
            - category
    """

    if not isinstance(resume_text, str):
        return []

    cleaned_text = clean_resume_text(resume_text)

    if not cleaned_text:
        return []

    matches = []

    found_positions: Set[Tuple[str, int, int]] = set()

    for search_term, canonical_skill, pattern in SKILL_PATTERNS:

        for match in pattern.finditer(cleaned_text):

            start = match.start()
            end = match.end()

            # Handle ambiguous short skill names.
            if canonical_skill in SHORT_SKILLS:

                if not _has_short_skill_context(
                    cleaned_text,
                    start,
                    end
                ):
                    continue

            match_key = (
                canonical_skill,
                start,
                end
            )

            if match_key in found_positions:
                continue

            found_positions.add(match_key)

            matches.append(
                {
                    "skill": canonical_skill,
                    "matched_text": match.group(0),
                    "start": start,
                    "end": end,
                    "category": get_skill_category(
                        canonical_skill
                    ),
                }
            )

    matches.sort(
        key=lambda item: item["start"]
    )

    return matches


# ---------------------------------------------------------
# 6. EXTRACT UNIQUE SKILLS
# ---------------------------------------------------------

def extract_skills_from_text(
    resume_text: str
) -> List[str]:
    """
    Extract unique canonical skills from resume text.

    This is the main function other ResumeIQ modules
    can use.

    Args:
        resume_text: Extracted resume text.

    Returns:
        List[str]: Unique canonical skill names.
    """

    matches = get_skill_matches(resume_text)

    extracted_skills = []
    seen_skills = set()

    for match in matches:

        skill = match["skill"]

        if skill not in seen_skills:

            extracted_skills.append(skill)

            seen_skills.add(skill)

    return extracted_skills


# ---------------------------------------------------------
# 7. ALTERNATE EXTRACTION FUNCTION
# ---------------------------------------------------------

def extract_skills(
    resume_text: str
) -> List[str]:
    """
    Convenient alias for extract_skills_from_text().

    Returns:
        List[str]: Extracted canonical skills.
    """

    return extract_skills_from_text(resume_text)


# ---------------------------------------------------------
# 8. SKILL CATEGORY IDENTIFICATION
# ---------------------------------------------------------

def get_skill_category(
    skill_name: str
) -> Optional[str]:
    """
    Find the category associated with a canonical skill.

    Args:
        skill_name: Skill name or recognized alias.

    Returns:
        str or None: Matching category.
    """

    canonical = normalize_skill(skill_name)

    if canonical is None:
        return None

    for category, category_skills in SKILL_CATEGORIES.items():

        if canonical in category_skills:
            return category

    return None


# ---------------------------------------------------------
# 9. CATEGORY-BASED EXTRACTION
# ---------------------------------------------------------

def extract_skills_by_category(
    resume_text: str
) -> Dict[str, List[str]]:
    """
    Group extracted skills by their categories.

    Args:
        resume_text: Extracted resume text.

    Returns:
        Dictionary containing category-wise skills.
    """

    extracted_skills = extract_skills_from_text(
        resume_text
    )

    categorized_skills = {}

    for skill in extracted_skills:

        category = get_skill_category(skill)

        if category is None:
            category = "Other"

        if category not in categorized_skills:
            categorized_skills[category] = []

        categorized_skills[category].append(skill)

    return categorized_skills


# ---------------------------------------------------------
# 10. SKILL EXTRACTION SUMMARY
# ---------------------------------------------------------

def get_extraction_summary(
    resume_text: str
) -> Dict[str, Any]:
    """
    Generate a summary of extracted resume skills.

    Returns:
        Dictionary containing:
            - total_skills
            - skills
            - categories
            - categorized_skills
            - detailed_matches
    """

    skills = extract_skills_from_text(resume_text)

    categorized_skills = extract_skills_by_category(
        resume_text
    )

    detailed_matches = get_skill_matches(
        resume_text
    )

    return {
        "total_skills": len(skills),
        "skills": skills,
        "categories": list(categorized_skills.keys()),
        "categorized_skills": categorized_skills,
        "detailed_matches": detailed_matches,
    }


# ---------------------------------------------------------
# 11. MODULE INFORMATION
# ---------------------------------------------------------

def get_extractor_info() -> Dict[str, int]:
    """
    Return information about the skill extraction database.
    """

    return {
        "canonical_skill_count": len(ALL_SKILLS),
        "alias_count": len(SKILL_ALIASES),
        "search_pattern_count": len(SKILL_PATTERNS),
    }
