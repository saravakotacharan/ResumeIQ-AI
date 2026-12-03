"""Original ResumeIQ UI components and HTML rendering helpers.

These functions are extracted from the user's original app.py.
The existing HTML/CSS classes and wording are intentionally preserved.
"""

import html
import re
import streamlit as st


def render_html(markup):
    """Render custom HTML safely without Markdown code-block formatting."""
    compact_html = re.sub(r"\s*\n\s*", " ", str(markup)).strip()
    st.markdown(compact_html, unsafe_allow_html=True)


def safe_html(value):
    return html.escape(str(value))


def render_analysis_launchpad(target_label, required_skills, user_type):
    preview_skills = required_skills[:6]
    preview_html = "".join(
        f'<span class="target-skill-mini">{safe_html(skill)}</span>'
        for skill in preview_skills
    )

    remaining_count = max(0, len(required_skills) - len(preview_skills))

    if remaining_count:
        preview_html += (
            f'<span class="target-skill-mini">+{remaining_count} more</span>'
        )

    mode_copy = (
        "Personal resume intelligence with skill gaps and role recommendations."
        if user_type == "Student"
        else "Professional screening intelligence for an HR requirement."
    )

    launch_html = (
        '<div class="launchpad">'
        '<div class="launch-primary">'
        '<div class="launch-eyebrow">Smart Analysis Launchpad</div>'
        '<div class="launch-title">Your AI resume workspace is ready</div>'
        f'<div class="launch-copy">{safe_html(mode_copy)} Upload a readable PDF, then click the Analyze button to run the complete analysis pipeline.</div>'
        '<div class="launch-feature-grid">'
        '<div class="launch-feature">'
        '<div class="launch-feature-icon">📄</div>'
        '<div class="launch-feature-title">PDF Intelligence</div>'
        '<div class="launch-feature-copy">Text, skills, sections, and evidence are extracted automatically.</div>'
        '</div>'
        '<div class="launch-feature">'
        '<div class="launch-feature-icon">🧠</div>'
        '<div class="launch-feature-title">Explainable ATS</div>'
        '<div class="launch-feature-copy">Every final score is built from weighted and semantic analysis.</div>'
        '</div>'
        '<div class="launch-feature">'
        '<div class="launch-feature-icon">🚀</div>'
        '<div class="launch-feature-title">Career Actions</div>'
        '<div class="launch-feature-copy">Receive missing skills, role matches, and improvement suggestions.</div>'
        '</div>'
        '</div>'
        '</div>'
        '<div class="launch-target">'
        '<div class="launch-eyebrow">Active Target</div>'
        f'<div class="target-role">{safe_html(target_label)}</div>'
        f'<div class="target-count">{len(required_skills)} required skills selected</div>'
        f'<div class="target-skill-preview">{preview_html}</div>'
        '</div>'
        '</div>'
    )

    st.markdown(
        launch_html,
        unsafe_allow_html=True
    )


def render_section_header(icon, eyebrow, title, subtitle):
    render_html(
        f"""
        <div class="section-intro">
            <div class="section-icon">{icon}</div>
            <div>
                <div class="section-kicker">{safe_html(eyebrow)}</div>
                <div class="section-title">{safe_html(title)}</div>
                <div class="section-copy">{safe_html(subtitle)}</div>
            </div>
        </div>
        """
    )


def render_chip_group(items, tone="primary", empty_text="No items available"):
    if not items:
        st.markdown(
            f'<div class="chip-wrap"><span class="skill-chip chip-muted">{safe_html(empty_text)}</span></div>',
            unsafe_allow_html=True
        )
        return

    chips = "".join(
        f'<span class="skill-chip chip-{tone}">'
        f'<span class="chip-dot"></span>{safe_html(item)}</span>'
        for item in items
    )

    st.markdown(
        f'<div class="chip-wrap">{chips}</div>',
        unsafe_allow_html=True
    )



def build_chip_html(items, tone="primary", empty_text="No items available"):
    if not items:
        return (
            f'<span class="skill-chip chip-muted">'
            f'<span class="chip-dot"></span>{safe_html(empty_text)}</span>'
        )

    return "".join(
        f'<span class="skill-chip chip-{tone}">'
        f'<span class="chip-dot"></span>{safe_html(item)}</span>'
        for item in items
    )


def render_colored_chip_card(
    title,
    icon,
    items,
    section_tone,
    chip_tone,
    subtitle,
    empty_text="No items available"
):
    chips = build_chip_html(items, chip_tone, empty_text)

    render_html(
        f"""
        <div class="color-section-card section-{section_tone}">
            <div class="color-section-heading">
                <div class="color-section-icon">{icon}</div>
                <div class="color-section-title">{safe_html(title)}</div>
            </div>
            <div class="color-section-subtitle">{safe_html(subtitle)}</div>
            <div class="chip-wrap">{chips}</div>
        </div>
        """
    )


def render_tab_banner(icon, title, copy, tone):
    render_html(
        f"""
        <div class="tab-banner tab-banner-{tone}">
            <div class="tab-banner-icon">{icon}</div>
            <div>
                <div class="tab-banner-title">{safe_html(title)}</div>
                <div class="tab-banner-copy">{safe_html(copy)}</div>
            </div>
        </div>
        """
    )


def render_metric_grid(metrics):
    cards = []

    for metric in metrics:
        card_html = (
            f'<div class="metric-color-card metric-{metric["tone"]}">'
            f'<div class="metric-card-icon">{metric["icon"]}</div>'
            f'<div class="metric-card-label">{safe_html(metric["label"])}</div>'
            f'<div class="metric-card-value">{safe_html(metric["value"])}</div>'
            f'</div>'
        )
        cards.append(card_html)

    dashboard_html = (
        '<div class="metric-color-grid">'
        + "".join(cards)
        + '</div>'
    )

    st.markdown(
        dashboard_html,
        unsafe_allow_html=True
    )


def render_score_breakdown(
    final_ats_score,
    weighted_score,
    semantic_score,
    completeness_score
):
    scores = [
        ("Final ATS Score", final_ats_score, "score-final"),
        ("Weighted Skill Score", weighted_score, "score-weighted"),
        ("Semantic AI Score", semantic_score, "score-semantic"),
        ("Section Completeness", completeness_score, "score-complete")
    ]

    cards = []

    for label, score, css_class in scores:
        safe_score = max(0.0, min(100.0, float(score)))

        card_html = (
            f'<div class="score-breakdown-card {css_class}">'
            f'<div class="score-top-line">'
            f'<div class="score-name">{safe_html(label)}</div>'
            f'<div class="score-value">{safe_score:.2f}%</div>'
            f'</div>'
            f'<div class="score-track">'
            f'<div class="score-fill" style="width:{safe_score:.2f}%"></div>'
            f'</div>'
            f'</div>'
        )

        cards.append(card_html)

    breakdown_html = (
        '<div class="score-breakdown-grid">'
        + "".join(cards)
        + '</div>'
    )

    st.markdown(
        breakdown_html,
        unsafe_allow_html=True
    )


def render_color_explainer(required_skills):
    chips = build_chip_html(required_skills, "muted", "No required skills selected")

    render_html(
        f"""
        <div class="color-explainer">
            <div class="color-explainer-title">🌈 How to read this section</div>
            <div class="color-explainer-copy">
                Blue shows every detected skill, green shows evidence that matches
                the target role, red highlights skill gaps, and gold shows the
                complete list of required skills.
            </div>
            <div class="chip-wrap">{chips}</div>
        </div>
        """
    )


def render_empty_state(is_bulk=False):
    if is_bulk:
        icon = "📂"
        title = "Your candidate workspace is ready"
        copy = (
            "Upload multiple PDF resumes to compare candidates, calculate Final ATS scores, "
            "rank applicants, and export a professional screening report."
        )
        step_1 = ("01 • Upload", "Add candidate PDFs", "Upload several resumes in one batch.")
        step_2 = ("02 • Analyze", "AI screening", "Weighted and semantic matching run automatically.")
        step_3 = ("03 • Rank", "Compare candidates", "Review ranking, charts, and downloadable reports.")
    else:
        icon = "📄"
        title = "Start with a resume PDF"
        copy = (
            "Upload a resume to generate ATS scores, matched and missing skills, "
            "resume-quality checks, role recommendations, and exportable reports."
        )
        step_1 = ("01 • Upload", "Add a resume", "Choose a readable PDF resume.")
        step_2 = ("02 • Analyze", "Run AI analysis", "The system extracts text, skills, and sections.")
        step_3 = ("03 • Improve", "Review results", "Use recommendations to strengthen the resume.")

    render_html(
        f"""
        <div class="empty-state">
            <div class="empty-icon">{icon}</div>
            <div class="empty-title">{safe_html(title)}</div>
            <div class="empty-copy">{safe_html(copy)}</div>
            <div class="step-grid">
                <div class="step-card">
                    <div class="step-number">{safe_html(step_1[0])}</div>
                    <div class="step-title">{safe_html(step_1[1])}</div>
                    <div class="step-copy">{safe_html(step_1[2])}</div>
                </div>
                <div class="step-card">
                    <div class="step-number">{safe_html(step_2[0])}</div>
                    <div class="step-title">{safe_html(step_2[1])}</div>
                    <div class="step-copy">{safe_html(step_2[2])}</div>
                </div>
                <div class="step-card">
                    <div class="step-number">{safe_html(step_3[0])}</div>
                    <div class="step-title">{safe_html(step_3[1])}</div>
                    <div class="step-copy">{safe_html(step_3[2])}</div>
                </div>
            </div>
        </div>
        """
    )


def render_status_panel(candidate_status, final_score, context_text):
    if candidate_status == "Highly Suitable Candidate":
        css_class = "status-high"
        icon = "🟢"
        copy = "Strong alignment with the selected requirement. This profile is ready for priority review."
    elif candidate_status == "Suitable Candidate":
        css_class = "status-mid"
        icon = "🟡"
        copy = "Good overall alignment, with a few areas that can be improved before shortlisting."
    else:
        css_class = "status-low"
        icon = "🔴"
        copy = "The profile needs stronger alignment with the selected role or job requirement."

    render_html(
        f"""
        <div class="status-panel {css_class}">
            <div class="status-icon">{icon}</div>
            <div class="status-kicker">Candidate Decision</div>
            <div class="status-title">{safe_html(candidate_status)}</div>
            <div class="status-copy">
                Final ATS Score: <strong>{final_score:.2f}%</strong><br>
                {safe_html(copy)}<br><br>
                <strong>{safe_html(context_text)}</strong>
            </div>
        </div>
        """
    )


def render_role_cards(top_roles):
    cards = []

    for index, (role, score) in enumerate(top_roles, start=1):
        medal = ["🥇", "🥈", "🥉"][index - 1] if index <= 3 else "•"

        card_html = (
            f'<div class="role-card">'
            f'<div class="role-rank">{medal} RECOMMENDATION {index}</div>'
            f'<div class="role-name">{safe_html(role)}</div>'
            f'<div class="role-score">{score:.2f}% profile match</div>'
            f'</div>'
        )

        cards.append(card_html)

    roles_html = (
        '<div class="role-grid">'
        + "".join(cards)
        + '</div>'
    )

    st.markdown(
        roles_html,
        unsafe_allow_html=True
    )


def render_recommendation_items(items):
    if not items:
        st.success("Your resume structure and skills look strong.")
        return

    for index, item in enumerate(items, start=1):
        item_html = (
            f'<div class="recommendation-item">'
            f'<strong>{index:02d}</strong>&nbsp;&nbsp;{safe_html(item)}'
            f'</div>'
        )

        st.markdown(
            item_html,
            unsafe_allow_html=True
        )
