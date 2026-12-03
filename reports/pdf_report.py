
"""
ResumeIQ - PDF Report Generator
================================

Purpose:
    Generates professional PDF reports for candidate screening.

Features:
    1. Individual candidate PDF reports.
    2. Bulk candidate summary reports.
    3. Candidate details.
    4. Matched and missing skills.
    5. Weighted skill score.
    6. Semantic AI score.
    7. Final ATS score.
    8. Candidate suitability status.
    9. Job recommendations.

Library:
    FPDF2

Note:
    This module generates PDF bytes.
    Streamlit download buttons are handled separately
    in the UI layer.
"""

from fpdf import FPDF


# ============================================================
# PDF CONFIGURATION
# ============================================================

class ResumeIQPDF(FPDF):
    """
    Custom PDF class for ResumeIQ reports.
    """

    def header(self):
        """
        Add the report heading to every page.
        """

        self.set_font("Helvetica", "B", 16)

        self.cell(
            0,
            10,
            "ResumeIQ - Candidate Screening Report",
            align="C",
            new_x="LMARGIN",
            new_y="NEXT"
        )

        self.set_draw_color(100, 100, 100)

        self.line(
            10,
            self.get_y(),
            200,
            self.get_y()
        )

        self.ln(8)

    def footer(self):
        """
        Add page number to every page.
        """

        self.set_y(-15)

        self.set_font("Helvetica", "I", 8)

        self.cell(
            0,
            10,
            f"ResumeIQ | Page {self.page_no()}",
            align="C"
        )


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def _safe_value(value, default="N/A"):
    """
    Return a safe value for PDF display.
    """

    if value is None:
        return default

    if isinstance(value, str) and not value.strip():
        return default

    return str(value)


def _format_skills(skills):
    """
    Convert a skill list into readable PDF text.
    """

    if not skills:
        return "None"

    if isinstance(skills, str):
        return skills

    return ", ".join(
        str(skill) for skill in skills
    )


def _add_section_heading(pdf, heading):
    """
    Add a formatted section heading.
    """

    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 12)

    pdf.set_fill_color(230, 235, 245)

    pdf.cell(
        0,
        9,
        heading,
        fill=True,
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(2)


def _add_detail(pdf, label, value):
    """
    Add one label-value pair to the report.
    """

    pdf.set_font("Helvetica", "B", 10)

    pdf.write(6, f"{label}: ")

    pdf.set_font("Helvetica", "", 10)

    pdf.multi_cell(
        0,
        6,
        _safe_value(value)
    )


def _add_skill_list(pdf, heading, skills):
    """
    Add a skill section with automatic page-break support.
    """

    _add_section_heading(pdf, heading)

    pdf.set_font("Helvetica", "", 10)

    skill_text = _format_skills(skills)

    pdf.multi_cell(
        0,
        7,
        skill_text
    )


# ============================================================
# INDIVIDUAL CANDIDATE REPORT
# ============================================================

def generate_candidate_pdf(candidate):
    """
    Generate a PDF report for one candidate.

    Args:
        candidate (dict):
            Candidate screening result.

    Returns:
        bytes:
            Generated PDF file content.
    """

    if not isinstance(candidate, dict):
        raise TypeError(
            "Candidate must be provided as a dictionary."
        )

    pdf = ResumeIQPDF()

    pdf.set_auto_page_break(
        auto=True,
        margin=20
    )

    pdf.add_page()

    # --------------------------------------------------------
    # Candidate information
    # --------------------------------------------------------

    _add_section_heading(
        pdf,
        "1. Candidate Information"
    )

    _add_detail(
        pdf,
        "Candidate Name",
        candidate.get("candidate_name")
    )

    _add_detail(
        pdf,
        "Email",
        candidate.get("email")
    )

    _add_detail(
        pdf,
        "Phone",
        candidate.get("phone")
    )

    _add_detail(
        pdf,
        "Selected Job Role",
        candidate.get("selected_domain")
    )

    # --------------------------------------------------------
    # Skills analysis
    # --------------------------------------------------------

    _add_section_heading(
        pdf,
        "2. Skills Analysis"
    )

    matched_skills = candidate.get(
        "matched_skills",
        candidate.get("found_skills", [])
    )

    missing_skills = candidate.get(
        "missing_skills",
        []
    )

    _add_skill_list(
        pdf,
        "Matched Skills",
        matched_skills
    )

    _add_skill_list(
        pdf,
        "Missing Skills",
        missing_skills
    )

    # --------------------------------------------------------
    # ATS score analysis
    # --------------------------------------------------------

    _add_section_heading(
        pdf,
        "3. ATS Score Analysis"
    )

    _add_detail(
        pdf,
        "Weighted Skill Score",
        candidate.get("ats_score")
    )

    _add_detail(
        pdf,
        "Semantic AI Score",
        candidate.get("semantic_score")
    )

    _add_detail(
        pdf,
        "Final ATS Score",
        candidate.get("final_ats_score")
    )

    _add_detail(
        pdf,
        "Candidate Status",
        candidate.get("candidate_status")
    )

    # --------------------------------------------------------
    # Job recommendations
    # --------------------------------------------------------

    _add_section_heading(
        pdf,
        "4. Job Recommendations"
    )

    _add_detail(
        pdf,
        "Top Recommended Role",
        candidate.get("top_role")
    )

    _add_detail(
        pdf,
        "Top Role Match Score",
        candidate.get("top_role_score")
    )

    # --------------------------------------------------------
    # Report note
    # --------------------------------------------------------

    _add_section_heading(
        pdf,
        "5. Report Interpretation"
    )

    pdf.set_font("Helvetica", "", 9)

    pdf.multi_cell(
        0,
        6,
        (
            "This report summarizes the candidate's resume-based "
            "skill matching and semantic similarity results. "
            "The scores are automated screening indicators and "
            "should not be treated as proof of actual proficiency "
            "or as a substitute for technical assessment."
        )
    )

    # Return PDF bytes.
    return bytes(pdf.output())


# ============================================================
# BULK CANDIDATE PDF REPORT
# ============================================================

def generate_bulk_pdf(candidates):
    """
    Generate a summary PDF for multiple candidates.

    Args:
        candidates (list):
            List of candidate screening result dictionaries.

    Returns:
        bytes:
            Generated PDF file content.
    """

    if candidates is None:
        raise ValueError(
            "Candidate list cannot be None."
        )

    if not isinstance(candidates, (list, tuple)):
        raise TypeError(
            "Candidates must be provided as a list or tuple."
        )

    pdf = ResumeIQPDF()

    pdf.set_auto_page_break(
        auto=True,
        margin=20
    )

    pdf.add_page()

    _add_section_heading(
        pdf,
        "Bulk Candidate Screening Summary"
    )

    _add_detail(
        pdf,
        "Total Candidates",
        len(candidates)
    )

    if not candidates:

        pdf.ln(5)

        pdf.multi_cell(
            0,
            7,
            "No candidate screening results are available."
        )

    for index, candidate in enumerate(candidates, start=1):

        if not isinstance(candidate, dict):
            raise TypeError(
                f"Candidate at position {index} must be a dictionary."
            )

        pdf.ln(4)

        _add_section_heading(
            pdf,
            f"Candidate {index}"
        )

        _add_detail(
            pdf,
            "Candidate Name",
            candidate.get("candidate_name")
        )

        _add_detail(
            pdf,
            "Email",
            candidate.get("email")
        )

        _add_detail(
            pdf,
            "Selected Job Role",
            candidate.get("selected_domain")
        )

        _add_detail(
            pdf,
            "Final ATS Score",
            candidate.get("final_ats_score")
        )

        _add_detail(
            pdf,
            "Candidate Status",
            candidate.get("candidate_status")
        )

        _add_detail(
            pdf,
            "Top Recommended Role",
            candidate.get("top_role")
        )

    return bytes(pdf.output())


# ============================================================
# PDF REPORT INFORMATION
# ============================================================

def get_pdf_report_configuration():
    """
    Return PDF report generator configuration.
    """

    return {
        "report_name": "ResumeIQ Candidate Screening Report",
        "file_format": "PDF",
        "supports_individual_reports": True,
        "supports_bulk_reports": True,
        "library": "FPDF2",
        "includes_candidate_details": True,
        "includes_skill_analysis": True,
        "includes_score_analysis": True,
        "includes_job_recommendations": True
    }
