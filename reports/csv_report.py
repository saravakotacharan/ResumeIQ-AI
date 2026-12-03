
"""
ResumeIQ - CSV Report Generator
================================

Purpose:
    Generates CSV reports for individual candidates and
    multiple candidates.

Features:
    1. Individual candidate CSV reports.
    2. Bulk candidate CSV reports.
    3. Candidate skill details.
    4. Weighted skill scores.
    5. Semantic AI scores.
    6. Final ATS scores.
    7. Candidate suitability status.
    8. Job recommendations.

Note:
    This module generates CSV data only.
    Streamlit download buttons will be handled separately
    in the UI layer.
"""

import csv
import io


# ============================================================
# CSV COLUMN CONFIGURATION
# ============================================================

CSV_COLUMNS = [
    "Candidate Name",
    "Email",
    "Phone",
    "Selected Job Role",
    "Matched Skills",
    "Missing Skills",
    "Weighted Skill Score",
    "Semantic AI Score",
    "Final ATS Score",
    "Candidate Status",
    "Top Recommended Role",
    "Top Role Match Score"
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def _safe_value(value, default="N/A"):
    """
    Convert missing or invalid values into safe CSV values.
    """

    if value is None:
        return default

    if isinstance(value, str) and not value.strip():
        return default

    return value


def _format_skills(skills):
    """
    Convert a skill list into a comma-separated string.
    """

    if not skills:
        return "None"

    if isinstance(skills, str):
        return skills

    return ", ".join(
        str(skill) for skill in skills
    )


def _prepare_candidate_row(candidate):
    """
    Convert one candidate result dictionary into a CSV row.

    Supports the result keys used by the ResumeIQ scoring module.
    """

    if not isinstance(candidate, dict):
        raise TypeError(
            "Each candidate must be provided as a dictionary."
        )

    matched_skills = candidate.get(
        "matched_skills",
        candidate.get("found_skills", [])
    )

    missing_skills = candidate.get(
        "missing_skills",
        []
    )

    return {
        "Candidate Name": _safe_value(
            candidate.get("candidate_name")
        ),

        "Email": _safe_value(
            candidate.get("email")
        ),

        "Phone": _safe_value(
            candidate.get("phone")
        ),

        "Selected Job Role": _safe_value(
            candidate.get("selected_domain")
        ),

        "Matched Skills": _format_skills(
            matched_skills
        ),

        "Missing Skills": _format_skills(
            missing_skills
        ),

        "Weighted Skill Score": _safe_value(
            candidate.get("ats_score")
        ),

        "Semantic AI Score": _safe_value(
            candidate.get("semantic_score")
        ),

        "Final ATS Score": _safe_value(
            candidate.get("final_ats_score")
        ),

        "Candidate Status": _safe_value(
            candidate.get("candidate_status")
        ),

        "Top Recommended Role": _safe_value(
            candidate.get("top_role")
        ),

        "Top Role Match Score": _safe_value(
            candidate.get("top_role_score")
        )
    }


# ============================================================
# INDIVIDUAL CANDIDATE CSV
# ============================================================

def generate_candidate_csv(candidate):
    """
    Generate a CSV report for one candidate.

    Args:
        candidate (dict):
            Candidate screening result.

    Returns:
        str:
            CSV content as a string.
    """

    candidate_row = _prepare_candidate_row(candidate)

    output = io.StringIO(newline="")

    writer = csv.DictWriter(
        output,
        fieldnames=CSV_COLUMNS,
        extrasaction="ignore"
    )

    writer.writeheader()
    writer.writerow(candidate_row)

    return output.getvalue()


# ============================================================
# BULK CANDIDATE CSV
# ============================================================

def generate_bulk_csv(candidates):
    """
    Generate a CSV report for multiple candidates.

    Args:
        candidates (list):
            List of candidate screening result dictionaries.

    Returns:
        str:
            CSV content as a string.
    """

    if candidates is None:
        raise ValueError(
            "Candidate list cannot be None."
        )

    if not isinstance(candidates, (list, tuple)):
        raise TypeError(
            "Candidates must be provided as a list or tuple."
        )

    output = io.StringIO(newline="")

    writer = csv.DictWriter(
        output,
        fieldnames=CSV_COLUMNS,
        extrasaction="ignore"
    )

    writer.writeheader()

    for candidate in candidates:

        candidate_row = _prepare_candidate_row(candidate)

        writer.writerow(candidate_row)

    return output.getvalue()


# ============================================================
# CSV BYTE CONVERSION
# ============================================================

def generate_candidate_csv_bytes(candidate):
    """
    Generate CSV content as UTF-8 bytes.

    Useful for Streamlit download buttons.
    """

    csv_content = generate_candidate_csv(candidate)

    return csv_content.encode("utf-8-sig")


def generate_bulk_csv_bytes(candidates):
    """
    Generate bulk CSV content as UTF-8 bytes.

    UTF-8 with BOM improves compatibility with Microsoft Excel.
    """

    csv_content = generate_bulk_csv(candidates)

    return csv_content.encode("utf-8-sig")


# ============================================================
# MODULE INFORMATION
# ============================================================

def get_csv_report_configuration():
    """
    Return information about the CSV report generator.
    """

    return {
        "report_name": "ResumeIQ Candidate Screening Report",
        "file_format": "CSV",
        "supports_individual_reports": True,
        "supports_bulk_reports": True,
        "total_columns": len(CSV_COLUMNS),
        "columns": CSV_COLUMNS.copy(),
        "encoding": "UTF-8 with BOM for Excel compatibility"
    }
