import streamlit as st
import re
import io
import csv
import tempfile
import os
import html
import hashlib

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import fitz
from fpdf import FPDF

# ResumeIQ modular configuration imports
from config.job_domains import job_domains
from config.skills import get_all_skills
from config.skill_weights import skill_weights
from models.embeddings import calculate_similarity

# Backward-compatible name used by the original ResumeIQ interface.
# This keeps the original UI and role-selection behaviour unchanged.
skills_list = get_all_skills()



# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="ResumeIQ | AI Career Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# INTERACTIVE UI THEME
# ============================================================

st.markdown(
    """
    <style>
        :root {
            --bg-deep: #06101f;
            --bg-main: #0a1628;
            --panel: rgba(15, 29, 50, 0.88);
            --panel-strong: rgba(18, 36, 61, 0.96);
            --panel-soft: rgba(30, 52, 82, 0.68);
            --line: rgba(148, 163, 184, 0.18);
            --text: #f8fafc;
            --muted: #9fb0c8;
            --primary: #6d5dfc;
            --primary-2: #3b82f6;
            --cyan: #22d3ee;
            --green: #22c55e;
            --amber: #f59e0b;
            --red: #ef4444;
        }

        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at 18% 8%, rgba(59, 130, 246, 0.15), transparent 28%),
                radial-gradient(circle at 83% 2%, rgba(109, 93, 252, 0.18), transparent 30%),
                linear-gradient(180deg, #07111f 0%, #0b1729 48%, #081321 100%);
            color: var(--text);
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        .block-container {
            max-width: 1450px;
            padding-top: 1.25rem;
            padding-bottom: 3rem;
            padding-left: 2.2rem;
            padding-right: 2.2rem;
        }

        section[data-testid="stSidebar"] {
            width: 330px !important;
            background:
                radial-gradient(circle at 0% 0%, rgba(59, 130, 246, 0.13), transparent 35%),
                linear-gradient(180deg, #06101f 0%, #091628 100%);
            border-right: 1px solid rgba(148, 163, 184, 0.14);
        }

        section[data-testid="stSidebar"] > div {
            padding-top: 1rem;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span {
            color: #f8fafc !important;
        }

        h1, h2, h3, h4 {
            color: var(--text) !important;
            letter-spacing: -0.45px;
        }

        p, label, span {
            color: #dbe7f5;
        }

        /* Hero */
        .app-hero {
            position: relative;
            overflow: hidden;
            padding: 34px 36px;
            border-radius: 30px;
            border: 1px solid rgba(255, 255, 255, 0.13);
            background:
                linear-gradient(135deg, rgba(37, 99, 235, 0.96) 0%, rgba(109, 93, 252, 0.96) 48%, rgba(6, 182, 212, 0.93) 100%);
            box-shadow: 0 28px 80px rgba(15, 23, 42, 0.38);
            margin-bottom: 14px;
        }

        .app-hero::before {
            content: "";
            position: absolute;
            width: 420px;
            height: 420px;
            right: -160px;
            top: -230px;
            border-radius: 50%;
            background: rgba(255,255,255,0.18);
            filter: blur(2px);
        }

        .app-hero::after {
            content: "";
            position: absolute;
            width: 260px;
            height: 260px;
            right: 110px;
            bottom: -210px;
            border-radius: 50%;
            background: rgba(255,255,255,0.12);
        }

        .hero-grid {
            position: relative;
            z-index: 1;
            display: grid;
            grid-template-columns: minmax(0, 1.35fr) minmax(260px, 0.65fr);
            gap: 28px;
            align-items: center;
        }

        .hero-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 7px 12px;
            border-radius: 999px;
            background: rgba(255,255,255,0.16);
            border: 1px solid rgba(255,255,255,0.22);
            color: white;
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 0.7px;
            text-transform: uppercase;
            margin-bottom: 15px;
        }

        .hero-title {
            color: white;
            font-size: clamp(34px, 4vw, 52px);
            line-height: 1.05;
            font-weight: 900;
            letter-spacing: -1.5px;
            margin-bottom: 13px;
        }

        .hero-title span {
            color: #dff8ff;
        }

        .hero-subtitle {
            max-width: 780px;
            color: rgba(255,255,255,0.88);
            font-size: 16px;
            line-height: 1.7;
            margin-bottom: 22px;
        }

        .hero-pill-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
        }

        .hero-pill {
            padding: 8px 13px;
            border-radius: 999px;
            color: white;
            background: rgba(255,255,255,0.13);
            border: 1px solid rgba(255,255,255,0.22);
            font-size: 12px;
            font-weight: 800;
        }

        .hero-formula {
            backdrop-filter: blur(14px);
            background: rgba(7, 17, 31, 0.22);
            border: 1px solid rgba(255,255,255,0.18);
            border-radius: 23px;
            padding: 22px;
            color: white;
        }

        .formula-label {
            color: rgba(255,255,255,0.72);
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin-bottom: 10px;
        }

        .formula-score {
            font-size: 31px;
            font-weight: 900;
            margin-bottom: 4px;
        }

        .formula-copy {
            color: rgba(255,255,255,0.82);
            font-size: 12px;
            line-height: 1.6;
        }

        .build-row {
            display: flex;
            justify-content: flex-end;
            margin-bottom: 18px;
        }

        .build-badge {
            display: inline-flex;
            gap: 8px;
            align-items: center;
            background: rgba(15, 29, 50, 0.78);
            border: 1px solid var(--line);
            color: var(--muted);
            padding: 7px 11px;
            border-radius: 999px;
            font-size: 11px;
            font-weight: 700;
        }

        .pulse-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #22c55e;
            box-shadow: 0 0 0 5px rgba(34,197,94,0.12);
        }

        /* Sidebar */
        .sidebar-brand {
            padding: 18px;
            border-radius: 20px;
            background: linear-gradient(145deg, rgba(37,99,235,0.18), rgba(109,93,252,0.14));
            border: 1px solid rgba(96,165,250,0.2);
            margin-bottom: 18px;
        }

        .sidebar-brand-title {
            font-size: 21px;
            font-weight: 900;
            color: white;
            margin-bottom: 4px;
        }

        .sidebar-brand-copy {
            color: #9fb0c8;
            font-size: 12px;
            line-height: 1.55;
        }

        .sidebar-kicker {
            color: #7dd3fc;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin: 18px 0 8px;
        }

        .sidebar-summary {
            padding: 14px;
            border-radius: 16px;
            background: rgba(15, 29, 50, 0.78);
            border: 1px solid var(--line);
            margin-top: 14px;
        }

        .sidebar-summary-title {
            font-size: 12px;
            font-weight: 900;
            color: #bfdbfe;
            margin-bottom: 7px;
        }

        .sidebar-summary-value {
            color: white;
            font-size: 16px;
            font-weight: 900;
            margin-bottom: 4px;
        }

        .sidebar-summary-copy {
            color: #9fb0c8;
            font-size: 11px;
            line-height: 1.5;
        }

        .formula-mini {
            padding: 14px;
            border-radius: 16px;
            background: linear-gradient(145deg, rgba(109,93,252,0.14), rgba(34,211,238,0.08));
            border: 1px solid rgba(109,93,252,0.2);
            margin-top: 14px;
        }

        /* Section and content */
        .section-intro {
            display: flex;
            align-items: center;
            gap: 15px;
            padding: 6px 2px 14px;
        }

        .section-icon {
            display: grid;
            place-items: center;
            width: 48px;
            height: 48px;
            border-radius: 16px;
            background: linear-gradient(145deg, rgba(59,130,246,0.22), rgba(109,93,252,0.22));
            border: 1px solid rgba(96,165,250,0.22);
            font-size: 23px;
        }

        .section-kicker {
            color: #67e8f9;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin-bottom: 3px;
        }

        .section-title {
            color: white;
            font-size: 28px;
            font-weight: 900;
            line-height: 1.1;
            margin-bottom: 4px;
        }

        .section-copy {
            color: var(--muted);
            font-size: 13px;
            line-height: 1.55;
        }

        .surface-card {
            border-radius: 22px;
            padding: 18px;
            background: var(--panel);
            border: 1px solid var(--line);
            box-shadow: 0 16px 45px rgba(0,0,0,0.18);
        }

        .file-summary {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 18px;
            padding: 16px 18px;
            border-radius: 18px;
            background: linear-gradient(145deg, rgba(30,52,82,0.82), rgba(15,29,50,0.88));
            border: 1px solid rgba(96,165,250,0.18);
            margin: 12px 0 18px;
        }

        .file-name {
            color: white;
            font-size: 15px;
            font-weight: 900;
            margin-bottom: 3px;
        }

        .file-meta {
            color: var(--muted);
            font-size: 12px;
        }

        .target-pill {
            flex: 0 0 auto;
            padding: 8px 12px;
            border-radius: 999px;
            background: rgba(34,211,238,0.1);
            color: #a5f3fc;
            border: 1px solid rgba(34,211,238,0.22);
            font-size: 12px;
            font-weight: 800;
        }

        /* Uploader */
        div[data-testid="stFileUploader"] {
            background:
                linear-gradient(145deg, rgba(18,36,61,0.92), rgba(11,23,41,0.92));
            border-radius: 22px;
            border: 1px dashed rgba(56,189,248,0.65);
            padding: 14px;
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.02);
        }

        div[data-testid="stFileUploader"] section {
            min-height: 130px;
            border-radius: 16px;
            background: rgba(2, 6, 23, 0.28);
        }

        div[data-testid="stFileUploader"] button {
            border-radius: 12px !important;
            border: 1px solid rgba(96,165,250,0.35) !important;
        }

        /* Metrics */
        div[data-testid="stMetric"] {
            min-height: 118px;
            background:
                linear-gradient(145deg, rgba(25,46,76,0.96), rgba(13,28,49,0.96));
            border: 1px solid rgba(148, 163, 184, 0.17);
            border-radius: 20px;
            padding: 18px;
            box-shadow: 0 14px 38px rgba(0,0,0,0.16);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        div[data-testid="stMetric"]:hover {
            transform: translateY(-3px);
            border-color: rgba(96,165,250,0.42);
        }

        div[data-testid="stMetricLabel"] {
            color: #a9bdd6 !important;
            font-weight: 800;
        }

        div[data-testid="stMetricValue"] {
            color: #ffffff !important;
            font-weight: 900;
            letter-spacing: -0.6px;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            padding: 5px;
            border-radius: 16px;
            background: rgba(6, 16, 31, 0.66);
            border: 1px solid rgba(148,163,184,0.12);
        }

        .stTabs [data-baseweb="tab"] {
            height: 44px;
            border-radius: 12px;
            padding: 0 16px;
            background: transparent;
            color: #a9bdd6;
            border: none;
            font-weight: 800;
        }

        .stTabs [aria-selected="true"] {
            color: white !important;
            background: linear-gradient(135deg, #2563eb, #6d5dfc) !important;
            box-shadow: 0 8px 22px rgba(37,99,235,0.25);
        }

        /* Form controls */
        div[data-baseweb="select"] > div,
        div[data-testid="stTextArea"] textarea,
        div[data-testid="stTextInput"] input {
            background: rgba(4, 12, 25, 0.84) !important;
            color: #f8fafc !important;
            border-radius: 13px !important;
            border: 1px solid rgba(148, 163, 184, 0.22) !important;
        }

        div[data-testid="stTextArea"] textarea:focus,
        div[data-testid="stTextInput"] input:focus {
            border-color: rgba(96,165,250,0.58) !important;
            box-shadow: 0 0 0 3px rgba(59,130,246,0.11) !important;
        }

        /* Buttons */
        .stButton > button,
        .stDownloadButton > button {
            width: 100%;
            min-height: 44px;
            background: linear-gradient(135deg, #2563eb, #6d5dfc) !important;
            color: white !important;
            border: 1px solid rgba(255,255,255,0.08) !important;
            border-radius: 13px !important;
            font-weight: 900 !important;
            box-shadow: 0 12px 28px rgba(37, 99, 235, 0.21);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 16px 34px rgba(37, 99, 235, 0.3);
        }

        /* Alerts and expanders */
        div[data-testid="stAlert"] {
            border-radius: 16px;
            border: 1px solid rgba(148,163,184,0.12);
        }

        div[data-testid="stExpander"] {
            background: rgba(15, 29, 50, 0.76);
            border-radius: 18px;
            border: 1px solid var(--line);
        }

        div[data-testid="stDataFrame"] {
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(148,163,184,0.15);
        }

        /* Custom chips */
        .chip-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
            align-items: flex-start;
        }

        .skill-chip {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 8px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 800;
            border: 1px solid transparent;
        }

        .chip-primary {
            color: #dbeafe;
            background: rgba(59,130,246,0.12);
            border-color: rgba(96,165,250,0.22);
        }

        .chip-success {
            color: #bbf7d0;
            background: rgba(34,197,94,0.11);
            border-color: rgba(74,222,128,0.22);
        }

        .chip-danger {
            color: #fecaca;
            background: rgba(239,68,68,0.11);
            border-color: rgba(248,113,113,0.22);
        }

        .chip-muted {
            color: #cbd5e1;
            background: rgba(148,163,184,0.1);
            border-color: rgba(148,163,184,0.17);
        }

        .chip-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: currentColor;
            opacity: 0.85;
        }

        /* Status */
        .status-panel {
            border-radius: 22px;
            padding: 22px;
            border: 1px solid;
            min-height: 210px;
        }

        .status-high {
            background: linear-gradient(145deg, rgba(22,163,74,0.17), rgba(15,29,50,0.9));
            border-color: rgba(74,222,128,0.27);
        }

        .status-mid {
            background: linear-gradient(145deg, rgba(217,119,6,0.16), rgba(15,29,50,0.9));
            border-color: rgba(251,191,36,0.27);
        }

        .status-low {
            background: linear-gradient(145deg, rgba(220,38,38,0.16), rgba(15,29,50,0.9));
            border-color: rgba(248,113,113,0.27);
        }

        .status-icon {
            font-size: 30px;
            margin-bottom: 13px;
        }

        .status-kicker {
            color: #a9bdd6;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.8px;
            text-transform: uppercase;
        }

        .status-title {
            color: white;
            font-size: 22px;
            font-weight: 900;
            margin: 4px 0 7px;
        }

        .status-copy {
            color: #b9c8da;
            font-size: 13px;
            line-height: 1.6;
        }

        /* Empty state */
        .empty-state {
            padding: 34px;
            border-radius: 24px;
            background:
                linear-gradient(145deg, rgba(18,36,61,0.88), rgba(8,19,34,0.88));
            border: 1px solid rgba(96,165,250,0.17);
            text-align: center;
            margin-top: 16px;
        }

        .empty-icon {
            width: 66px;
            height: 66px;
            margin: 0 auto 14px;
            display: grid;
            place-items: center;
            border-radius: 20px;
            background: linear-gradient(145deg, rgba(37,99,235,0.22), rgba(109,93,252,0.22));
            border: 1px solid rgba(96,165,250,0.2);
            font-size: 30px;
        }

        .empty-title {
            color: white;
            font-size: 21px;
            font-weight: 900;
            margin-bottom: 6px;
        }

        .empty-copy {
            color: #9fb0c8;
            font-size: 13px;
            line-height: 1.65;
            max-width: 620px;
            margin: 0 auto;
        }

        .step-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 12px;
            margin-top: 20px;
        }

        .step-card {
            padding: 15px;
            border-radius: 16px;
            background: rgba(2,6,23,0.3);
            border: 1px solid rgba(148,163,184,0.12);
            text-align: left;
        }

        .step-number {
            color: #67e8f9;
            font-size: 11px;
            font-weight: 900;
            margin-bottom: 5px;
        }

        .step-title {
            color: white;
            font-size: 13px;
            font-weight: 900;
            margin-bottom: 3px;
        }

        .step-copy {
            color: #8fa3bc;
            font-size: 11px;
            line-height: 1.5;
        }

        /* Recommendation cards */
        .role-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 13px;
            margin: 8px 0 20px;
        }

        .role-card {
            padding: 18px;
            border-radius: 18px;
            background: linear-gradient(145deg, rgba(29,48,78,0.92), rgba(12,27,48,0.92));
            border: 1px solid rgba(96,165,250,0.16);
        }

        .role-rank {
            color: #67e8f9;
            font-size: 11px;
            font-weight: 900;
            margin-bottom: 7px;
        }

        .role-name {
            color: white;
            font-size: 17px;
            font-weight: 900;
            margin-bottom: 5px;
        }

        .role-score {
            color: #bfdbfe;
            font-size: 13px;
            font-weight: 800;
        }

        .report-card {
            padding: 20px;
            border-radius: 20px;
            background: linear-gradient(145deg, rgba(28,48,78,0.95), rgba(13,29,50,0.95));
            border: 1px solid rgba(96,165,250,0.17);
            min-height: 150px;
            margin-bottom: 12px;
        }

        .report-icon {
            font-size: 28px;
            margin-bottom: 9px;
        }

        .report-title {
            color: white;
            font-size: 17px;
            font-weight: 900;
            margin-bottom: 5px;
        }

        .report-copy {
            color: #9fb0c8;
            font-size: 12px;
            line-height: 1.6;
        }

        .recommendation-item {
            padding: 13px 15px;
            border-radius: 15px;
            background: rgba(15,29,50,0.76);
            border: 1px solid rgba(148,163,184,0.12);
            margin-bottom: 9px;
            color: #dbe7f5;
            font-size: 13px;
            line-height: 1.55;
        }


        /* =====================================================
           COLOR-CODED INTERACTIVE SECTIONS
        ===================================================== */

        @keyframes cardRise {
            from {
                opacity: 0;
                transform: translateY(14px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes softGlow {
            0%, 100% {
                box-shadow: 0 16px 42px rgba(0,0,0,0.18);
            }
            50% {
                box-shadow: 0 20px 52px rgba(59,130,246,0.18);
            }
        }

        @keyframes gradientMove {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Each tab gets its own identity color */
        .stTabs [data-baseweb="tab"]:nth-child(1) {
            color: #c4b5fd;
            background: rgba(124,58,237,0.09);
        }

        .stTabs [data-baseweb="tab"]:nth-child(2) {
            color: #67e8f9;
            background: rgba(6,182,212,0.09);
        }

        .stTabs [data-baseweb="tab"]:nth-child(3) {
            color: #fcd34d;
            background: rgba(245,158,11,0.09);
        }

        .stTabs [data-baseweb="tab"]:nth-child(4) {
            color: #f9a8d4;
            background: rgba(236,72,153,0.09);
        }

        .stTabs [data-baseweb="tab"]:nth-child(5) {
            color: #86efac;
            background: rgba(34,197,94,0.09);
        }

        .stTabs [data-baseweb="tab"]:nth-child(1)[aria-selected="true"] {
            background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
        }

        .stTabs [data-baseweb="tab"]:nth-child(2)[aria-selected="true"] {
            background: linear-gradient(135deg, #0891b2, #2563eb) !important;
        }

        .stTabs [data-baseweb="tab"]:nth-child(3)[aria-selected="true"] {
            background: linear-gradient(135deg, #d97706, #f59e0b) !important;
        }

        .stTabs [data-baseweb="tab"]:nth-child(4)[aria-selected="true"] {
            background: linear-gradient(135deg, #db2777, #7c3aed) !important;
        }

        .stTabs [data-baseweb="tab"]:nth-child(5)[aria-selected="true"] {
            background: linear-gradient(135deg, #16a34a, #0891b2) !important;
        }

        /* Different metric colors across column groups */
        div[data-testid="stHorizontalBlock"] > div:nth-child(1) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(37,99,235,0.30), rgba(15,29,50,0.97));
            border-color: rgba(96,165,250,0.38);
        }

        div[data-testid="stHorizontalBlock"] > div:nth-child(2) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(16,185,129,0.25), rgba(15,29,50,0.97));
            border-color: rgba(52,211,153,0.34);
        }

        div[data-testid="stHorizontalBlock"] > div:nth-child(3) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(124,58,237,0.27), rgba(15,29,50,0.97));
            border-color: rgba(167,139,250,0.35);
        }

        div[data-testid="stHorizontalBlock"] > div:nth-child(4) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(245,158,11,0.25), rgba(15,29,50,0.97));
            border-color: rgba(251,191,36,0.33);
        }

        div[data-testid="stHorizontalBlock"] > div:nth-child(5) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(236,72,153,0.24), rgba(15,29,50,0.97));
            border-color: rgba(244,114,182,0.32);
        }

        div[data-testid="stHorizontalBlock"] > div:nth-child(6) div[data-testid="stMetric"] {
            background: linear-gradient(145deg, rgba(239,68,68,0.24), rgba(15,29,50,0.97));
            border-color: rgba(248,113,113,0.32);
        }

        /* Dashboard metric cards */
        .metric-color-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 14px;
            margin: 4px 0 20px;
        }

        .metric-color-card {
            position: relative;
            overflow: hidden;
            min-height: 128px;
            padding: 19px;
            border-radius: 22px;
            border: 1px solid rgba(255,255,255,0.12);
            animation: cardRise 0.45s ease both;
            transition: transform 0.2s ease, filter 0.2s ease;
        }

        .metric-color-card:hover {
            transform: translateY(-5px) scale(1.01);
            filter: brightness(1.08);
        }

        .metric-color-card::after {
            content: "";
            position: absolute;
            width: 100px;
            height: 100px;
            right: -32px;
            top: -35px;
            border-radius: 50%;
            background: rgba(255,255,255,0.10);
        }

        .metric-blue {
            background: linear-gradient(145deg, #1d4ed8, #172554);
        }

        .metric-green {
            background: linear-gradient(145deg, #059669, #064e3b);
        }

        .metric-purple {
            background: linear-gradient(145deg, #7c3aed, #312e81);
        }

        .metric-orange {
            background: linear-gradient(145deg, #d97706, #7c2d12);
        }

        .metric-pink {
            background: linear-gradient(145deg, #db2777, #831843);
        }

        .metric-red {
            background: linear-gradient(145deg, #dc2626, #7f1d1d);
        }

        .metric-card-icon {
            font-size: 22px;
            margin-bottom: 13px;
        }

        .metric-card-label {
            color: rgba(255,255,255,0.72);
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.65px;
            text-transform: uppercase;
            margin-bottom: 5px;
        }

        .metric-card-value {
            color: white;
            font-size: 27px;
            line-height: 1;
            font-weight: 950;
            letter-spacing: -0.8px;
        }

        /* Tab banners */
        .tab-banner {
            position: relative;
            overflow: hidden;
            display: flex;
            align-items: center;
            gap: 15px;
            padding: 18px 20px;
            border-radius: 20px;
            margin: 8px 0 18px;
            border: 1px solid rgba(255,255,255,0.12);
            animation: cardRise 0.35s ease both;
        }

        .tab-banner::after {
            content: "";
            position: absolute;
            width: 150px;
            height: 150px;
            right: -55px;
            top: -76px;
            border-radius: 50%;
            background: rgba(255,255,255,0.09);
        }

        .tab-banner-purple {
            background: linear-gradient(120deg, rgba(124,58,237,0.38), rgba(37,99,235,0.18));
            border-color: rgba(167,139,250,0.30);
        }

        .tab-banner-cyan {
            background: linear-gradient(120deg, rgba(8,145,178,0.38), rgba(37,99,235,0.18));
            border-color: rgba(34,211,238,0.30);
        }

        .tab-banner-amber {
            background: linear-gradient(120deg, rgba(217,119,6,0.36), rgba(245,158,11,0.12));
            border-color: rgba(251,191,36,0.29);
        }

        .tab-banner-pink {
            background: linear-gradient(120deg, rgba(219,39,119,0.34), rgba(124,58,237,0.17));
            border-color: rgba(244,114,182,0.28);
        }

        .tab-banner-green {
            background: linear-gradient(120deg, rgba(22,163,74,0.35), rgba(8,145,178,0.17));
            border-color: rgba(74,222,128,0.28);
        }

        .tab-banner-icon {
            width: 46px;
            height: 46px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 15px;
            background: rgba(255,255,255,0.12);
            border: 1px solid rgba(255,255,255,0.13);
            font-size: 22px;
        }

        .tab-banner-title {
            color: white;
            font-size: 17px;
            font-weight: 900;
            margin-bottom: 3px;
        }

        .tab-banner-copy {
            color: #cbd5e1;
            font-size: 12px;
            line-height: 1.55;
        }

        /* Full section cards for chips */
        .color-section-card {
            position: relative;
            overflow: hidden;
            min-height: 188px;
            padding: 19px;
            border-radius: 22px;
            border: 1px solid;
            animation: cardRise 0.45s ease both;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .color-section-card:hover {
            transform: translateY(-4px);
            animation: softGlow 2.8s ease-in-out infinite;
        }

        .color-section-card::before {
            content: "";
            position: absolute;
            inset: 0 0 auto 0;
            height: 4px;
            background: var(--section-accent);
        }

        .section-blue {
            --section-accent: linear-gradient(90deg, #3b82f6, #22d3ee);
            background: linear-gradient(145deg, rgba(37,99,235,0.22), rgba(15,29,50,0.93));
            border-color: rgba(96,165,250,0.30);
        }

        .section-green {
            --section-accent: linear-gradient(90deg, #22c55e, #14b8a6);
            background: linear-gradient(145deg, rgba(22,163,74,0.21), rgba(15,29,50,0.93));
            border-color: rgba(74,222,128,0.28);
        }

        .section-red {
            --section-accent: linear-gradient(90deg, #ef4444, #f97316);
            background: linear-gradient(145deg, rgba(220,38,38,0.21), rgba(15,29,50,0.93));
            border-color: rgba(248,113,113,0.28);
        }

        .section-amber {
            --section-accent: linear-gradient(90deg, #f59e0b, #facc15);
            background: linear-gradient(145deg, rgba(217,119,6,0.20), rgba(15,29,50,0.93));
            border-color: rgba(251,191,36,0.27);
        }

        .section-purple {
            --section-accent: linear-gradient(90deg, #8b5cf6, #ec4899);
            background: linear-gradient(145deg, rgba(124,58,237,0.22), rgba(15,29,50,0.93));
            border-color: rgba(167,139,250,0.28);
        }

        .section-cyan {
            --section-accent: linear-gradient(90deg, #06b6d4, #3b82f6);
            background: linear-gradient(145deg, rgba(8,145,178,0.21), rgba(15,29,50,0.93));
            border-color: rgba(34,211,238,0.28);
        }

        .color-section-heading {
            position: relative;
            z-index: 1;
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 8px;
        }

        .color-section-icon {
            width: 36px;
            height: 36px;
            display: grid;
            place-items: center;
            border-radius: 12px;
            background: rgba(255,255,255,0.09);
            font-size: 18px;
        }

        .color-section-title {
            color: white;
            font-size: 17px;
            font-weight: 900;
        }

        .color-section-subtitle {
            position: relative;
            z-index: 1;
            color: #aebfd2;
            font-size: 11px;
            line-height: 1.5;
            margin-bottom: 14px;
        }

        .color-section-card .chip-wrap {
            position: relative;
            z-index: 1;
        }

        /* Score composition */
        .score-breakdown-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 13px;
            margin: 8px 0 15px;
        }

        .score-breakdown-card {
            padding: 16px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.12);
        }

        .score-final {
            background: linear-gradient(145deg, rgba(124,58,237,0.30), rgba(37,99,235,0.14));
            border-color: rgba(167,139,250,0.29);
        }

        .score-weighted {
            background: linear-gradient(145deg, rgba(22,163,74,0.27), rgba(20,184,166,0.12));
            border-color: rgba(74,222,128,0.27);
        }

        .score-semantic {
            background: linear-gradient(145deg, rgba(8,145,178,0.28), rgba(37,99,235,0.12));
            border-color: rgba(34,211,238,0.27);
        }

        .score-complete {
            background: linear-gradient(145deg, rgba(217,119,6,0.27), rgba(245,158,11,0.11));
            border-color: rgba(251,191,36,0.27);
        }

        .score-top-line {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            margin-bottom: 10px;
        }

        .score-name {
            color: #dbeafe;
            font-size: 12px;
            font-weight: 850;
        }

        .score-value {
            color: white;
            font-size: 15px;
            font-weight: 950;
        }

        .score-track {
            height: 8px;
            overflow: hidden;
            border-radius: 999px;
            background: rgba(2,6,23,0.45);
        }

        .score-fill {
            height: 100%;
            border-radius: 999px;
            background: linear-gradient(90deg, #ffffff, rgba(255,255,255,0.55));
            box-shadow: 0 0 18px rgba(255,255,255,0.18);
        }

        /* Skill chips become more vivid */
        .chip-primary {
            color: #dbeafe;
            background: linear-gradient(135deg, rgba(37,99,235,0.28), rgba(8,145,178,0.16));
            border-color: rgba(96,165,250,0.36);
        }

        .chip-success {
            color: #dcfce7;
            background: linear-gradient(135deg, rgba(22,163,74,0.28), rgba(13,148,136,0.16));
            border-color: rgba(74,222,128,0.36);
        }

        .chip-danger {
            color: #fee2e2;
            background: linear-gradient(135deg, rgba(220,38,38,0.28), rgba(234,88,12,0.14));
            border-color: rgba(248,113,113,0.36);
        }

        .chip-muted {
            color: #fef3c7;
            background: linear-gradient(135deg, rgba(217,119,6,0.20), rgba(71,85,105,0.13));
            border-color: rgba(251,191,36,0.26);
        }

        .skill-chip {
            transition: transform 0.18s ease, filter 0.18s ease;
        }

        .skill-chip:hover {
            transform: translateY(-2px) scale(1.03);
            filter: brightness(1.14);
        }

        /* Three recommendation cards use three different colors */
        .role-card:nth-child(1) {
            background: linear-gradient(145deg, rgba(245,158,11,0.30), rgba(120,53,15,0.38));
            border-color: rgba(251,191,36,0.34);
        }

        .role-card:nth-child(2) {
            background: linear-gradient(145deg, rgba(59,130,246,0.28), rgba(30,64,175,0.36));
            border-color: rgba(96,165,250,0.34);
        }

        .role-card:nth-child(3) {
            background: linear-gradient(145deg, rgba(236,72,153,0.26), rgba(107,33,168,0.34));
            border-color: rgba(244,114,182,0.32);
        }

        .role-card {
            transition: transform 0.2s ease, filter 0.2s ease;
        }

        .role-card:hover {
            transform: translateY(-5px);
            filter: brightness(1.09);
        }

        /* Reports use distinct colors */
        .report-csv {
            background: linear-gradient(145deg, rgba(8,145,178,0.30), rgba(30,64,175,0.30));
            border-color: rgba(34,211,238,0.28);
        }

        .report-pdf {
            background: linear-gradient(145deg, rgba(124,58,237,0.31), rgba(219,39,119,0.25));
            border-color: rgba(216,180,254,0.28);
        }

        .report-bulk-csv {
            background: linear-gradient(145deg, rgba(22,163,74,0.28), rgba(8,145,178,0.24));
            border-color: rgba(74,222,128,0.27);
        }

        .report-bulk-pdf {
            background: linear-gradient(145deg, rgba(217,119,6,0.28), rgba(220,38,38,0.23));
            border-color: rgba(251,191,36,0.27);
        }

        .report-card {
            transition: transform 0.2s ease, filter 0.2s ease;
        }

        .report-card:hover {
            transform: translateY(-5px);
            filter: brightness(1.08);
        }

        /* Improvement items alternate colors */
        .recommendation-item:nth-of-type(4n+1) {
            background: linear-gradient(120deg, rgba(37,99,235,0.20), rgba(15,29,50,0.78));
            border-left: 4px solid #3b82f6;
        }

        .recommendation-item:nth-of-type(4n+2) {
            background: linear-gradient(120deg, rgba(22,163,74,0.18), rgba(15,29,50,0.78));
            border-left: 4px solid #22c55e;
        }

        .recommendation-item:nth-of-type(4n+3) {
            background: linear-gradient(120deg, rgba(217,119,6,0.18), rgba(15,29,50,0.78));
            border-left: 4px solid #f59e0b;
        }

        .recommendation-item:nth-of-type(4n) {
            background: linear-gradient(120deg, rgba(219,39,119,0.18), rgba(15,29,50,0.78));
            border-left: 4px solid #ec4899;
        }

        .recommendation-item {
            transition: transform 0.18s ease;
        }

        .recommendation-item:hover {
            transform: translateX(5px);
        }

        /* Colorful explainer */
        .color-explainer {
            min-height: 188px;
            padding: 20px;
            border-radius: 22px;
            background:
                linear-gradient(135deg, rgba(124,58,237,0.22), rgba(8,145,178,0.20), rgba(22,163,74,0.13));
            background-size: 200% 200%;
            animation: gradientMove 7s ease infinite;
            border: 1px solid rgba(103,232,249,0.24);
        }

        .color-explainer-title {
            color: white;
            font-size: 17px;
            font-weight: 900;
            margin-bottom: 7px;
        }

        .color-explainer-copy {
            color: #b8c9dc;
            font-size: 12px;
            line-height: 1.65;
            margin-bottom: 15px;
        }

        @media (max-width: 900px) {
            .metric-color-grid,
            .score-breakdown-grid {
                grid-template-columns: 1fr;
            }
        }

        @media (max-width: 980px) {
            .hero-grid {
                grid-template-columns: 1fr;
            }

            .hero-formula {
                display: none;
            }

            .role-grid,
            .step-grid {
                grid-template-columns: 1fr;
            }

            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }
        }

        /* Stable dashboard rendering and readable card sizing */
        .metric-color-grid,
        .score-breakdown-grid,
        .role-grid {
            width: 100%;
        }

        .metric-color-card,
        .score-breakdown-card,
        .role-card {
            box-sizing: border-box;
        }

        .metric-card-value {
            font-size: clamp(24px, 2.2vw, 31px);
        }

        .score-breakdown-card {
            min-height: 104px;
        }

        .score-name {
            font-size: 13px;
        }

        .score-value {
            font-size: 17px;
        }


        /* =====================================================
           BUILD 3.5 - INTERACTIVE TOP DASHBOARD
        ===================================================== */

        @keyframes heroFloat {
            0%, 100% { transform: translate3d(0, 0, 0) scale(1); }
            50% { transform: translate3d(0, -10px, 0) scale(1.03); }
        }

        @keyframes heroPulse {
            0%, 100% { opacity: 0.48; transform: scale(0.94); }
            50% { opacity: 0.95; transform: scale(1.06); }
        }

        @keyframes signalMove {
            0% { transform: scaleY(0.35); opacity: 0.45; }
            50% { transform: scaleY(1); opacity: 1; }
            100% { transform: scaleY(0.55); opacity: 0.65; }
        }

        @keyframes scanLine {
            0% { transform: translateY(-110%); opacity: 0; }
            20% { opacity: 0.65; }
            80% { opacity: 0.65; }
            100% { transform: translateY(410%); opacity: 0; }
        }

        .next-hero {
            position: relative;
            overflow: hidden;
            border-radius: 32px;
            padding: 34px;
            margin-bottom: 16px;
            border: 1px solid rgba(147, 197, 253, 0.22);
            background:
                radial-gradient(circle at 12% 16%, rgba(34, 211, 238, 0.20), transparent 29%),
                radial-gradient(circle at 82% 9%, rgba(168, 85, 247, 0.26), transparent 32%),
                linear-gradient(135deg, #0f3ca8 0%, #4f46e5 45%, #0891b2 100%);
            box-shadow:
                0 28px 80px rgba(2, 6, 23, 0.42),
                inset 0 1px 0 rgba(255,255,255,0.16);
        }

        .next-hero::before,
        .next-hero::after {
            content: "";
            position: absolute;
            border-radius: 50%;
            pointer-events: none;
        }

        .next-hero::before {
            width: 360px;
            height: 360px;
            right: -110px;
            top: -190px;
            background: rgba(255,255,255,0.12);
            animation: heroFloat 8s ease-in-out infinite;
        }

        .next-hero::after {
            width: 230px;
            height: 230px;
            left: 45%;
            bottom: -175px;
            background: rgba(255,255,255,0.10);
            animation: heroFloat 10s ease-in-out infinite reverse;
        }

        .next-hero-grid {
            position: relative;
            z-index: 2;
            display: grid;
            grid-template-columns: minmax(0, 1.35fr) minmax(300px, 0.65fr);
            gap: 28px;
            align-items: stretch;
        }

        .hero-live-row {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 10px;
            margin-bottom: 17px;
        }

        .hero-live-badge {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            padding: 8px 13px;
            border-radius: 999px;
            background: rgba(7, 17, 31, 0.24);
            border: 1px solid rgba(255,255,255,0.20);
            color: white;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.75px;
            text-transform: uppercase;
            backdrop-filter: blur(14px);
        }

        .hero-live-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #4ade80;
            box-shadow: 0 0 0 5px rgba(74,222,128,0.16);
            animation: heroPulse 1.8s ease-in-out infinite;
        }

        .hero-version-chip {
            padding: 8px 12px;
            border-radius: 999px;
            color: rgba(255,255,255,0.86);
            background: rgba(255,255,255,0.10);
            border: 1px solid rgba(255,255,255,0.16);
            font-size: 11px;
            font-weight: 800;
        }

        .next-hero-title {
            max-width: 780px;
            color: white;
            font-size: clamp(38px, 4.6vw, 61px);
            line-height: 1.02;
            font-weight: 950;
            letter-spacing: -2.2px;
            margin-bottom: 14px;
        }

        .next-hero-title span {
            color: #cffafe;
            text-shadow: 0 0 35px rgba(207,250,254,0.22);
        }

        .next-hero-copy {
            max-width: 800px;
            color: rgba(255,255,255,0.84);
            font-size: 16px;
            line-height: 1.72;
            margin-bottom: 22px;
        }

        .hero-action-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 11px;
            max-width: 760px;
        }

        .hero-action-card {
            min-height: 86px;
            padding: 14px;
            border-radius: 17px;
            background: rgba(7,17,31,0.20);
            border: 1px solid rgba(255,255,255,0.16);
            backdrop-filter: blur(15px);
            transition: transform 0.22s ease, background 0.22s ease, border-color 0.22s ease;
        }

        .hero-action-card:hover {
            transform: translateY(-5px);
            background: rgba(7,17,31,0.30);
            border-color: rgba(255,255,255,0.31);
        }

        .hero-action-icon {
            font-size: 19px;
            margin-bottom: 8px;
        }

        .hero-action-title {
            color: white;
            font-size: 12px;
            font-weight: 900;
            margin-bottom: 3px;
        }

        .hero-action-copy {
            color: rgba(255,255,255,0.66);
            font-size: 10px;
            line-height: 1.45;
        }

        .ai-console {
            position: relative;
            overflow: hidden;
            min-height: 315px;
            border-radius: 25px;
            padding: 22px;
            background:
                linear-gradient(155deg, rgba(4,12,25,0.62), rgba(15,29,50,0.40));
            border: 1px solid rgba(255,255,255,0.19);
            backdrop-filter: blur(18px);
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.10);
        }

        .ai-console::after {
            content: "";
            position: absolute;
            left: 0;
            right: 0;
            height: 42px;
            background: linear-gradient(180deg, transparent, rgba(34,211,238,0.16), transparent);
            animation: scanLine 4.2s linear infinite;
            pointer-events: none;
        }

        .console-top {
            position: relative;
            z-index: 2;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 20px;
        }

        .console-title {
            color: white;
            font-size: 14px;
            font-weight: 900;
        }

        .console-status {
            padding: 6px 9px;
            border-radius: 999px;
            color: #bbf7d0;
            background: rgba(34,197,94,0.13);
            border: 1px solid rgba(74,222,128,0.23);
            font-size: 9px;
            font-weight: 900;
            letter-spacing: 0.55px;
            text-transform: uppercase;
        }

        .console-orbit {
            position: relative;
            z-index: 2;
            width: 138px;
            height: 138px;
            margin: 5px auto 18px;
            display: grid;
            place-items: center;
            border-radius: 50%;
            border: 1px solid rgba(103,232,249,0.28);
            background:
                radial-gradient(circle, rgba(34,211,238,0.28) 0 12%, transparent 13%),
                radial-gradient(circle, rgba(59,130,246,0.13) 0 42%, transparent 43%),
                rgba(2,6,23,0.18);
            box-shadow:
                0 0 0 16px rgba(34,211,238,0.035),
                0 0 45px rgba(34,211,238,0.16);
            animation: heroFloat 5.6s ease-in-out infinite;
        }

        .console-orbit::before,
        .console-orbit::after {
            content: "";
            position: absolute;
            border-radius: 50%;
            border: 1px dashed rgba(255,255,255,0.20);
        }

        .console-orbit::before {
            width: 108px;
            height: 108px;
        }

        .console-orbit::after {
            width: 70px;
            height: 70px;
        }

        .console-core {
            width: 48px;
            height: 48px;
            display: grid;
            place-items: center;
            border-radius: 16px;
            color: white;
            font-size: 22px;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
            box-shadow: 0 12px 30px rgba(37,99,235,0.42);
        }

        .signal-bars {
            position: relative;
            z-index: 2;
            height: 34px;
            display: flex;
            justify-content: center;
            align-items: flex-end;
            gap: 5px;
            margin-bottom: 17px;
        }

        .signal-bars span {
            width: 6px;
            border-radius: 999px;
            transform-origin: bottom;
            background: linear-gradient(180deg, #a5f3fc, #3b82f6);
            animation: signalMove 1.5s ease-in-out infinite;
        }

        .signal-bars span:nth-child(1) { height: 18px; animation-delay: 0s; }
        .signal-bars span:nth-child(2) { height: 29px; animation-delay: 0.14s; }
        .signal-bars span:nth-child(3) { height: 23px; animation-delay: 0.28s; }
        .signal-bars span:nth-child(4) { height: 34px; animation-delay: 0.42s; }
        .signal-bars span:nth-child(5) { height: 21px; animation-delay: 0.56s; }
        .signal-bars span:nth-child(6) { height: 30px; animation-delay: 0.70s; }
        .signal-bars span:nth-child(7) { height: 16px; animation-delay: 0.84s; }

        .console-checks {
            position: relative;
            z-index: 2;
            display: grid;
            gap: 9px;
        }

        .console-check {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            padding: 10px 12px;
            border-radius: 13px;
            background: rgba(2,6,23,0.20);
            border: 1px solid rgba(255,255,255,0.10);
        }

        .console-check-label {
            color: rgba(255,255,255,0.74);
            font-size: 10px;
            font-weight: 800;
        }

        .console-check-value {
            color: white;
            font-size: 10px;
            font-weight: 900;
        }

        .workflow-rail {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 10px;
            margin: 0 0 25px;
        }

        .workflow-step {
            position: relative;
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 13px 14px;
            border-radius: 17px;
            background: rgba(15,29,50,0.80);
            border: 1px solid rgba(148,163,184,0.15);
            box-shadow: 0 12px 30px rgba(0,0,0,0.13);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        .workflow-step:hover {
            transform: translateY(-4px);
            border-color: rgba(96,165,250,0.36);
        }

        .workflow-step-number {
            width: 34px;
            height: 34px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 12px;
            color: white;
            font-size: 11px;
            font-weight: 950;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
        }

        .workflow-step-title {
            color: white;
            font-size: 12px;
            font-weight: 900;
            margin-bottom: 2px;
        }

        .workflow-step-copy {
            color: #8fa3bc;
            font-size: 9px;
            line-height: 1.4;
        }

        .launchpad {
            display: grid;
            grid-template-columns: minmax(0, 1.35fr) minmax(260px, 0.65fr);
            gap: 15px;
            margin-bottom: 15px;
        }

        .launch-primary,
        .launch-target {
            position: relative;
            overflow: hidden;
            border-radius: 23px;
            padding: 20px;
            border: 1px solid rgba(148,163,184,0.16);
            box-shadow: 0 16px 42px rgba(0,0,0,0.14);
        }

        .launch-primary {
            background:
                radial-gradient(circle at 8% 5%, rgba(34,211,238,0.11), transparent 32%),
                linear-gradient(145deg, rgba(20,40,68,0.96), rgba(10,24,43,0.96));
        }

        .launch-target {
            background:
                radial-gradient(circle at 95% 0%, rgba(168,85,247,0.16), transparent 34%),
                linear-gradient(145deg, rgba(31,41,73,0.96), rgba(15,29,50,0.96));
        }

        .launch-eyebrow {
            color: #67e8f9;
            font-size: 10px;
            font-weight: 950;
            letter-spacing: 0.75px;
            text-transform: uppercase;
            margin-bottom: 7px;
        }

        .launch-title {
            color: white;
            font-size: 20px;
            font-weight: 950;
            letter-spacing: -0.35px;
            margin-bottom: 7px;
        }

        .launch-copy {
            color: #9fb0c8;
            font-size: 11px;
            line-height: 1.58;
        }

        .launch-feature-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 9px;
            margin-top: 15px;
        }

        .launch-feature {
            padding: 11px;
            border-radius: 14px;
            background: rgba(2,6,23,0.22);
            border: 1px solid rgba(148,163,184,0.11);
        }

        .launch-feature-icon {
            font-size: 16px;
            margin-bottom: 6px;
        }

        .launch-feature-title {
            color: white;
            font-size: 10px;
            font-weight: 900;
            margin-bottom: 2px;
        }

        .launch-feature-copy {
            color: #8195ae;
            font-size: 8.5px;
            line-height: 1.4;
        }

        .target-role {
            color: white;
            font-size: 22px;
            font-weight: 950;
            line-height: 1.1;
            margin-bottom: 6px;
        }

        .target-count {
            color: #c4b5fd;
            font-size: 11px;
            font-weight: 850;
            margin-bottom: 13px;
        }

        .target-skill-preview {
            display: flex;
            flex-wrap: wrap;
            gap: 7px;
        }

        .target-skill-mini {
            padding: 6px 8px;
            border-radius: 999px;
            color: #dbeafe;
            background: rgba(59,130,246,0.12);
            border: 1px solid rgba(96,165,250,0.20);
            font-size: 8.5px;
            font-weight: 850;
        }

        .upload-zone-title {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 15px;
            margin: 8px 0 9px;
        }

        .upload-zone-heading {
            color: white;
            font-size: 16px;
            font-weight: 900;
        }

        .upload-zone-note {
            color: #7dd3fc;
            font-size: 9px;
            font-weight: 850;
        }

        .upload-trust-row {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 9px;
            margin: 10px 0 17px;
        }

        .upload-trust-item {
            padding: 10px 12px;
            border-radius: 14px;
            background: rgba(15,29,50,0.72);
            border: 1px solid rgba(148,163,184,0.12);
            color: #9fb0c8;
            font-size: 9px;
            line-height: 1.45;
        }

        .upload-trust-item strong {
            display: block;
            color: white;
            font-size: 10px;
            margin-bottom: 2px;
        }

        .sidebar-brand-next {
            position: relative;
            overflow: hidden;
            padding: 18px;
            border-radius: 22px;
            background:
                radial-gradient(circle at 100% 0%, rgba(34,211,238,0.14), transparent 34%),
                linear-gradient(145deg, rgba(37,99,235,0.22), rgba(109,93,252,0.14));
            border: 1px solid rgba(96,165,250,0.24);
            margin-bottom: 18px;
        }

        .sidebar-logo-row {
            display: flex;
            align-items: center;
            gap: 11px;
            margin-bottom: 10px;
        }

        .sidebar-logo-mark {
            width: 42px;
            height: 42px;
            display: grid;
            place-items: center;
            border-radius: 14px;
            color: white;
            font-size: 21px;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
            box-shadow: 0 12px 28px rgba(37,99,235,0.27);
        }

        .sidebar-brand-next-title {
            color: white;
            font-size: 20px;
            font-weight: 950;
        }

        .sidebar-brand-next-copy {
            color: #9fb0c8;
            font-size: 11px;
            line-height: 1.55;
        }

        .sidebar-workflow {
            display: grid;
            gap: 8px;
            margin-top: 14px;
        }

        .sidebar-flow-item {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px;
            border-radius: 13px;
            background: rgba(15,29,50,0.66);
            border: 1px solid rgba(148,163,184,0.10);
        }

        .sidebar-flow-dot {
            width: 26px;
            height: 26px;
            display: grid;
            place-items: center;
            flex: 0 0 auto;
            border-radius: 9px;
            color: white;
            font-size: 9px;
            font-weight: 950;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
        }

        .sidebar-flow-title {
            color: #dbeafe;
            font-size: 10px;
            font-weight: 900;
        }

        .sidebar-flow-copy {
            color: #70849e;
            font-size: 8px;
            margin-top: 1px;
        }

        @media (max-width: 1100px) {
            .next-hero-grid,
            .launchpad {
                grid-template-columns: 1fr;
            }

            .ai-console {
                min-height: auto;
            }

            .hero-action-grid,
            .workflow-rail,
            .upload-trust-row {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }

        @media (max-width: 760px) {
            .next-hero {
                padding: 23px;
            }

            .next-hero-title {
                font-size: 37px;
            }

            .hero-action-grid,
            .workflow-rail,
            .launch-feature-grid,
            .upload-trust-row {
                grid-template-columns: 1fr;
            }
        }


        /* Build 3.6 rendering safeguards */
        .next-hero,
        .workflow-rail,
        .launchpad,
        .upload-trust-row {
            width: 100%;
            box-sizing: border-box;
        }

        .next-hero-grid > *,
        .workflow-step,
        .launch-primary,
        .launch-target {
            min-width: 0;
        }

        .next-hero-title,
        .next-hero-copy,
        .hero-action-copy,
        .workflow-step-copy,
        .launch-copy {
            overflow-wrap: anywhere;
        }

        .workflow-rail {
            align-items: stretch;
        }

        .workflow-step {
            min-height: 78px;
        }


        /* =====================================================
           BUILD 3.7 - DISTINCT COLOR INTERACTIVE EXPERIENCE
        ===================================================== */

        @keyframes colorFlow {
            0% {
                background-position: 0% 50%;
            }
            50% {
                background-position: 100% 50%;
            }
            100% {
                background-position: 0% 50%;
            }
        }

        @keyframes borderGlow {
            0%, 100% {
                box-shadow: 0 16px 42px rgba(0, 0, 0, 0.18);
            }
            50% {
                box-shadow: 0 20px 55px rgba(59, 130, 246, 0.26);
            }
        }

        .next-hero {
            background:
                radial-gradient(circle at 8% 8%, rgba(34, 211, 238, 0.26), transparent 25%),
                radial-gradient(circle at 85% 6%, rgba(244, 114, 182, 0.22), transparent 28%),
                radial-gradient(circle at 64% 90%, rgba(250, 204, 21, 0.12), transparent 25%),
                linear-gradient(125deg, #075985, #3730a3, #7e22ce, #0891b2);
            background-size: 180% 180%;
            animation: colorFlow 12s ease infinite;
        }

        /* Three hero feature cards use different colors */
        .hero-action-card:nth-child(1) {
            background:
                linear-gradient(145deg, rgba(245, 158, 11, 0.25), rgba(37, 99, 235, 0.18));
            border-color: rgba(251, 191, 36, 0.30);
        }

        .hero-action-card:nth-child(2) {
            background:
                linear-gradient(145deg, rgba(219, 39, 119, 0.24), rgba(124, 58, 237, 0.22));
            border-color: rgba(244, 114, 182, 0.30);
        }

        .hero-action-card:nth-child(3) {
            background:
                linear-gradient(145deg, rgba(22, 163, 74, 0.23), rgba(8, 145, 178, 0.20));
            border-color: rgba(74, 222, 128, 0.30);
        }

        .hero-action-card:nth-child(1):hover {
            box-shadow: 0 17px 35px rgba(245, 158, 11, 0.22);
        }

        .hero-action-card:nth-child(2):hover {
            box-shadow: 0 17px 35px rgba(219, 39, 119, 0.22);
        }

        .hero-action-card:nth-child(3):hover {
            box-shadow: 0 17px 35px rgba(34, 197, 94, 0.22);
        }

        /* AI console gets a cyan-purple glass gradient */
        .ai-console {
            background:
                radial-gradient(circle at 50% 32%, rgba(34, 211, 238, 0.14), transparent 34%),
                linear-gradient(155deg, rgba(30, 58, 138, 0.62), rgba(76, 29, 149, 0.50));
            border-color: rgba(165, 243, 252, 0.25);
        }

        /* Workflow uses four separate colors */
        .workflow-step:nth-child(1) {
            background: linear-gradient(145deg, rgba(37, 99, 235, 0.22), rgba(15, 29, 50, 0.92));
            border-color: rgba(96, 165, 250, 0.26);
        }

        .workflow-step:nth-child(2) {
            background: linear-gradient(145deg, rgba(124, 58, 237, 0.22), rgba(15, 29, 50, 0.92));
            border-color: rgba(167, 139, 250, 0.26);
        }

        .workflow-step:nth-child(3) {
            background: linear-gradient(145deg, rgba(8, 145, 178, 0.23), rgba(15, 29, 50, 0.92));
            border-color: rgba(34, 211, 238, 0.26);
        }

        .workflow-step:nth-child(4) {
            background: linear-gradient(145deg, rgba(22, 163, 74, 0.22), rgba(15, 29, 50, 0.92));
            border-color: rgba(74, 222, 128, 0.26);
        }

        .workflow-step:nth-child(1) .workflow-step-number {
            background: linear-gradient(145deg, #2563eb, #0891b2);
        }

        .workflow-step:nth-child(2) .workflow-step-number {
            background: linear-gradient(145deg, #7c3aed, #db2777);
        }

        .workflow-step:nth-child(3) .workflow-step-number {
            background: linear-gradient(145deg, #0891b2, #0d9488);
        }

        .workflow-step:nth-child(4) .workflow-step-number {
            background: linear-gradient(145deg, #16a34a, #d97706);
        }

        .workflow-step:hover {
            transform: translateY(-5px) scale(1.01);
        }

        /* Launchpad uses more colorful cards */
        .launch-primary {
            background:
                radial-gradient(circle at 0% 0%, rgba(34, 211, 238, 0.17), transparent 31%),
                radial-gradient(circle at 100% 100%, rgba(124, 58, 237, 0.14), transparent 33%),
                linear-gradient(145deg, rgba(15, 46, 78, 0.98), rgba(16, 24, 50, 0.98));
            animation: borderGlow 5s ease-in-out infinite;
        }

        .launch-target {
            background:
                radial-gradient(circle at 100% 0%, rgba(244, 114, 182, 0.20), transparent 35%),
                linear-gradient(145deg, rgba(76, 29, 149, 0.42), rgba(15, 29, 50, 0.98));
            border-color: rgba(216, 180, 254, 0.24);
        }

        .launch-feature:nth-child(1) {
            background: linear-gradient(145deg, rgba(37, 99, 235, 0.21), rgba(2, 6, 23, 0.26));
            border-color: rgba(96, 165, 250, 0.20);
        }

        .launch-feature:nth-child(2) {
            background: linear-gradient(145deg, rgba(219, 39, 119, 0.19), rgba(2, 6, 23, 0.26));
            border-color: rgba(244, 114, 182, 0.20);
        }

        .launch-feature:nth-child(3) {
            background: linear-gradient(145deg, rgba(22, 163, 74, 0.19), rgba(2, 6, 23, 0.26));
            border-color: rgba(74, 222, 128, 0.20);
        }

        .launch-feature {
            transition: transform 0.2s ease, filter 0.2s ease;
        }

        .launch-feature:hover {
            transform: translateY(-4px);
            filter: brightness(1.12);
        }

        /* Upload trust cards use three colors */
        .upload-trust-item:nth-child(1) {
            background: linear-gradient(145deg, rgba(37, 99, 235, 0.18), rgba(15, 29, 50, 0.82));
            border-color: rgba(96, 165, 250, 0.22);
        }

        .upload-trust-item:nth-child(2) {
            background: linear-gradient(145deg, rgba(124, 58, 237, 0.18), rgba(15, 29, 50, 0.82));
            border-color: rgba(167, 139, 250, 0.22);
        }

        .upload-trust-item:nth-child(3) {
            background: linear-gradient(145deg, rgba(22, 163, 74, 0.18), rgba(15, 29, 50, 0.82));
            border-color: rgba(74, 222, 128, 0.22);
        }

        .upload-trust-item {
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        .upload-trust-item:hover {
            transform: translateY(-4px);
            border-color: rgba(255,255,255,0.27);
        }

        /* Sidebar steps use different colors */
        .sidebar-flow-item:nth-child(1) {
            background: linear-gradient(145deg, rgba(37, 99, 235, 0.17), rgba(15,29,50,0.72));
        }

        .sidebar-flow-item:nth-child(2) {
            background: linear-gradient(145deg, rgba(124, 58, 237, 0.17), rgba(15,29,50,0.72));
        }

        .sidebar-flow-item:nth-child(3) {
            background: linear-gradient(145deg, rgba(22, 163, 74, 0.17), rgba(15,29,50,0.72));
        }

        .sidebar-flow-item:nth-child(1) .sidebar-flow-dot {
            background: linear-gradient(145deg, #2563eb, #0891b2);
        }

        .sidebar-flow-item:nth-child(2) .sidebar-flow-dot {
            background: linear-gradient(145deg, #7c3aed, #db2777);
        }

        .sidebar-flow-item:nth-child(3) .sidebar-flow-dot {
            background: linear-gradient(145deg, #16a34a, #d97706);
        }

        /* Empty state is now fully rendered and color coded */
        .empty-state {
            background:
                radial-gradient(circle at 10% 0%, rgba(37, 99, 235, 0.18), transparent 31%),
                radial-gradient(circle at 90% 10%, rgba(219, 39, 119, 0.14), transparent 31%),
                linear-gradient(145deg, rgba(18,36,61,0.94), rgba(8,19,34,0.94));
            border-color: rgba(96, 165, 250, 0.22);
        }

        .step-card:nth-child(1) {
            background: linear-gradient(145deg, rgba(37, 99, 235, 0.20), rgba(2,6,23,0.30));
            border-color: rgba(96,165,250,0.20);
        }

        .step-card:nth-child(2) {
            background: linear-gradient(145deg, rgba(124, 58, 237, 0.20), rgba(2,6,23,0.30));
            border-color: rgba(167,139,250,0.20);
        }

        .step-card:nth-child(3) {
            background: linear-gradient(145deg, rgba(22, 163, 74, 0.20), rgba(2,6,23,0.30));
            border-color: rgba(74,222,128,0.20);
        }

        .step-card {
            transition: transform 0.2s ease, filter 0.2s ease;
        }

        .step-card:hover {
            transform: translateY(-5px);
            filter: brightness(1.10);
        }

        /* More visible uploader */
        div[data-testid="stFileUploader"] {
            background:
                radial-gradient(circle at 0% 0%, rgba(34, 211, 238, 0.09), transparent 30%),
                linear-gradient(145deg, rgba(18,36,61,0.98), rgba(11,23,41,0.98));
            border-color: rgba(34, 211, 238, 0.72);
            transition: box-shadow 0.2s ease, border-color 0.2s ease;
        }

        div[data-testid="stFileUploader"]:hover {
            border-color: rgba(216, 180, 254, 0.85);
            box-shadow: 0 0 0 4px rgba(124,58,237,0.09);
        }


        /* =====================================================
           BUILD 3.9 - RELIABLE INTERACTIVE ROLE CHART
        ===================================================== */

        .role-intelligence-shell {
            position: relative;
            overflow: hidden;
            padding: 20px;
            border-radius: 22px;
            background:
                radial-gradient(circle at 0% 0%, rgba(59,130,246,0.14), transparent 34%),
                radial-gradient(circle at 100% 0%, rgba(236,72,153,0.10), transparent 30%),
                linear-gradient(145deg, rgba(15,29,50,0.98), rgba(8,19,34,0.98));
            border: 1px solid rgba(96,165,250,0.20);
            box-shadow: 0 18px 48px rgba(0,0,0,0.18);
        }

        .role-intelligence-header {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 18px;
            margin-bottom: 17px;
        }

        .role-intelligence-eyebrow {
            color: #67e8f9;
            font-size: 10px;
            font-weight: 950;
            letter-spacing: 0.75px;
            text-transform: uppercase;
            margin-bottom: 5px;
        }

        .role-intelligence-title {
            color: white;
            font-size: 20px;
            line-height: 1.15;
            font-weight: 950;
            margin-bottom: 5px;
        }

        .role-intelligence-copy {
            color: #9fb0c8;
            font-size: 11px;
            line-height: 1.55;
        }

        .role-intelligence-badge {
            flex: 0 0 auto;
            padding: 8px 11px;
            border-radius: 999px;
            color: #dcfce7;
            background: rgba(34,197,94,0.11);
            border: 1px solid rgba(74,222,128,0.23);
            font-size: 10px;
            font-weight: 900;
        }

        .role-chart-legend {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 15px;
        }

        .role-chart-legend-item {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 7px 10px;
            border-radius: 999px;
            color: #cbd5e1;
            background: rgba(2,6,23,0.25);
            border: 1px solid rgba(148,163,184,0.12);
            font-size: 9px;
            font-weight: 850;
        }

        .role-chart-legend-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }

        .legend-high { background: #22c55e; }
        .legend-medium { background: #f59e0b; }
        .legend-low { background: #ef4444; }

        .role-chart-scale {
            display: grid;
            grid-template-columns: minmax(170px, 0.34fr) minmax(320px, 1fr) 70px;
            gap: 14px;
            align-items: center;
            margin: 0 5px 8px;
            color: #64748b;
            font-size: 9px;
            font-weight: 800;
        }

        .role-chart-scale-values {
            display: flex;
            justify-content: space-between;
            padding: 0 1px;
        }

        .role-chart-scroll {
            max-height: 505px;
            overflow-y: auto;
            padding-right: 5px;
            scrollbar-width: thin;
            scrollbar-color: rgba(96,165,250,0.42) rgba(2,6,23,0.18);
        }

        .role-chart-scroll::-webkit-scrollbar {
            width: 7px;
        }

        .role-chart-scroll::-webkit-scrollbar-track {
            background: rgba(2,6,23,0.18);
            border-radius: 999px;
        }

        .role-chart-scroll::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, #3b82f6, #8b5cf6);
            border-radius: 999px;
        }

        .role-chart-row {
            display: grid;
            grid-template-columns: minmax(170px, 0.34fr) minmax(320px, 1fr) 70px;
            gap: 14px;
            align-items: center;
            min-height: 54px;
            padding: 9px 8px;
            border-radius: 15px;
            border: 1px solid transparent;
            transition: transform 0.18s ease, background 0.18s ease, border-color 0.18s ease;
        }

        .role-chart-row:hover {
            transform: translateX(4px);
            background: rgba(30,52,82,0.42);
            border-color: rgba(96,165,250,0.18);
        }

        .role-chart-name-wrap {
            display: flex;
            align-items: center;
            gap: 10px;
            min-width: 0;
        }

        .role-chart-rank {
            width: 30px;
            height: 30px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 10px;
            color: white;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
            font-size: 9px;
            font-weight: 950;
        }

        .role-chart-name {
            overflow: hidden;
            color: #f8fafc;
            font-size: 11px;
            font-weight: 900;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .role-chart-priority {
            margin-top: 2px;
            font-size: 8px;
            font-weight: 850;
        }

        .priority-high { color: #86efac; }
        .priority-medium { color: #fcd34d; }
        .priority-low { color: #fca5a5; }

        .role-chart-track {
            position: relative;
            height: 29px;
            overflow: visible;
            border-radius: 10px;
            background:
                linear-gradient(90deg,
                    rgba(239,68,68,0.055) 0%,
                    rgba(239,68,68,0.055) 60%,
                    rgba(245,158,11,0.065) 60%,
                    rgba(245,158,11,0.065) 80%,
                    rgba(34,197,94,0.065) 80%,
                    rgba(34,197,94,0.065) 100%);
            border: 1px solid rgba(148,163,184,0.10);
        }

        .role-chart-track::before,
        .role-chart-track::after {
            content: "";
            position: absolute;
            top: -4px;
            bottom: -4px;
            width: 1px;
            pointer-events: none;
        }

        .role-chart-track::before {
            left: 60%;
            background: repeating-linear-gradient(to bottom, #f59e0b 0 4px, transparent 4px 8px);
            opacity: 0.72;
        }

        .role-chart-track::after {
            left: 80%;
            background: repeating-linear-gradient(to bottom, #22c55e 0 4px, transparent 4px 8px);
            opacity: 0.78;
        }

        .role-chart-fill {
            position: relative;
            height: 100%;
            min-width: 4px;
            border-radius: 9px;
            background: linear-gradient(90deg, color-mix(in srgb, var(--role-color) 76%, white 24%), var(--role-color));
            box-shadow: 0 8px 20px color-mix(in srgb, var(--role-color) 23%, transparent);
            transform-origin: left center;
            animation: roleBarGrow 0.65s ease both;
            transition: filter 0.18s ease, transform 0.18s ease;
        }

        .role-chart-row:hover .role-chart-fill {
            filter: brightness(1.16);
            transform: scaleY(1.08);
        }

        @keyframes roleBarGrow {
            from { transform: scaleX(0); opacity: 0.30; }
            to { transform: scaleX(1); opacity: 1; }
        }

        .role-chart-score {
            color: white;
            font-size: 12px;
            font-weight: 950;
            text-align: right;
        }

        .role-chart-score small {
            display: block;
            margin-top: 2px;
            color: #71849d;
            font-size: 7px;
            font-weight: 800;
            letter-spacing: 0.4px;
            text-transform: uppercase;
        }

        .role-chart-note {
            display: flex;
            align-items: center;
            gap: 9px;
            margin-top: 15px;
            padding: 11px 13px;
            border-radius: 14px;
            color: #9fb0c8;
            background: rgba(2,6,23,0.25);
            border: 1px solid rgba(148,163,184,0.10);
            font-size: 9px;
            line-height: 1.5;
        }

        .role-chart-note-icon {
            width: 28px;
            height: 28px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 9px;
            color: white;
            background: linear-gradient(145deg, #0891b2, #7c3aed);
        }

        @media (max-width: 900px) {
            .role-chart-scale,
            .role-chart-row {
                grid-template-columns: minmax(125px, 0.42fr) minmax(190px, 1fr) 58px;
                gap: 9px;
            }

            .role-intelligence-header {
                flex-direction: column;
            }
        }



        /* =====================================================
           BUILD 4.1 - CONTROLLED ANALYSIS AND HR COMPARISON
        ===================================================== */

        .analysis-action-shell {
            display: grid;
            grid-template-columns: minmax(0, 1fr) auto;
            gap: 16px;
            align-items: center;
            padding: 17px 18px;
            margin: 10px 0 15px;
            border-radius: 19px;
            background:
                radial-gradient(circle at 0% 0%, rgba(34,211,238,0.10), transparent 34%),
                linear-gradient(145deg, rgba(18,36,61,0.96), rgba(10,24,43,0.96));
            border: 1px solid rgba(96,165,250,0.22);
            box-shadow: 0 13px 34px rgba(0,0,0,0.14);
        }

        .analysis-action-title {
            color: white;
            font-size: 15px;
            font-weight: 950;
            margin-bottom: 4px;
        }

        .analysis-action-copy {
            color: #9fb0c8;
            font-size: 10.5px;
            line-height: 1.55;
        }

        .analysis-action-badge {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            min-width: 112px;
            padding: 10px 13px;
            border-radius: 999px;
            color: #dbeafe;
            background: rgba(59,130,246,0.13);
            border: 1px solid rgba(96,165,250,0.24);
            font-size: 10px;
            font-weight: 900;
            text-align: center;
        }

        .analysis-result-note {
            margin: 4px 0 14px;
            padding: 11px 14px;
            border-radius: 14px;
            color: #bbf7d0;
            background: rgba(22,163,74,0.10);
            border: 1px solid rgba(74,222,128,0.20);
            font-size: 10px;
            font-weight: 800;
        }

        .bulk-intelligence-shell {
            position: relative;
            overflow: hidden;
            padding: 22px;
            border-radius: 25px;
            background:
                radial-gradient(circle at 0% 0%, rgba(37,99,235,0.15), transparent 31%),
                radial-gradient(circle at 100% 0%, rgba(219,39,119,0.12), transparent 31%),
                linear-gradient(145deg, rgba(15,29,50,0.98), rgba(7,19,35,0.98));
            border: 1px solid rgba(96,165,250,0.19);
            box-shadow: 0 20px 50px rgba(0,0,0,0.20);
        }

        .bulk-intelligence-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 18px;
            margin-bottom: 15px;
        }

        .bulk-intelligence-eyebrow {
            color: #67e8f9;
            font-size: 10px;
            font-weight: 950;
            letter-spacing: 0.75px;
            text-transform: uppercase;
            margin-bottom: 6px;
        }

        .bulk-intelligence-title {
            color: white;
            font-size: 23px;
            font-weight: 950;
            letter-spacing: -0.45px;
            margin-bottom: 5px;
        }

        .bulk-intelligence-copy {
            color: #9fb0c8;
            font-size: 10.5px;
            line-height: 1.55;
        }

        .bulk-intelligence-badge {
            flex: 0 0 auto;
            padding: 9px 12px;
            border-radius: 999px;
            color: #bbf7d0;
            background: rgba(22,163,74,0.11);
            border: 1px solid rgba(74,222,128,0.21);
            font-size: 9px;
            font-weight: 950;
        }

        .bulk-chart-legend {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 17px;
        }

        .bulk-legend-item {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 7px 10px;
            border-radius: 999px;
            color: #cbd5e1;
            background: rgba(2,6,23,0.30);
            border: 1px solid rgba(148,163,184,0.12);
            font-size: 8.8px;
            font-weight: 800;
        }

        .bulk-legend-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }

        .bulk-chart-scale {
            display: grid;
            grid-template-columns: minmax(190px, 0.42fr) minmax(320px, 1fr) 70px;
            gap: 12px;
            align-items: end;
            padding: 0 8px 8px;
            color: #70849e;
            font-size: 8px;
            font-weight: 900;
        }

        .bulk-scale-values {
            display: flex;
            justify-content: space-between;
        }

        .bulk-chart-scroll {
            max-height: 520px;
            overflow-y: auto;
            padding-right: 7px;
            scrollbar-width: thin;
            scrollbar-color: rgba(96,165,250,0.48) rgba(2,6,23,0.20);
        }

        .bulk-chart-row {
            position: relative;
            display: grid;
            grid-template-columns: minmax(190px, 0.42fr) minmax(320px, 1fr) 70px;
            gap: 12px;
            align-items: center;
            padding: 11px 8px;
            border-radius: 16px;
            margin-bottom: 7px;
            background: rgba(15,29,50,0.58);
            border: 1px solid rgba(148,163,184,0.10);
            transition: transform 0.20s ease, background 0.20s ease, border-color 0.20s ease;
        }

        .bulk-chart-row:hover {
            transform: translateX(5px);
            background: rgba(30,52,82,0.78);
            border-color: rgba(96,165,250,0.30);
        }

        .bulk-candidate-wrap {
            display: flex;
            align-items: center;
            gap: 10px;
            min-width: 0;
        }

        .bulk-rank-badge {
            width: 36px;
            height: 36px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 12px;
            color: white;
            font-size: 9px;
            font-weight: 950;
            background: linear-gradient(145deg, #2563eb, #7c3aed);
            box-shadow: 0 8px 20px rgba(37,99,235,0.20);
        }

        .bulk-candidate-name {
            color: white;
            font-size: 10.5px;
            font-weight: 900;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            margin-bottom: 3px;
        }

        .bulk-candidate-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 5px;
            color: #8fa3bc;
            font-size: 7.8px;
            font-weight: 750;
        }

        .bulk-status-high { color: #4ade80; }
        .bulk-status-mid { color: #fbbf24; }
        .bulk-status-low { color: #fb7185; }

        .bulk-bar-track {
            position: relative;
            height: 31px;
            overflow: hidden;
            border-radius: 11px;
            background:
                repeating-linear-gradient(
                    90deg,
                    rgba(148,163,184,0.035) 0,
                    rgba(148,163,184,0.035) 1px,
                    transparent 1px,
                    transparent 20%
                ),
                rgba(2,6,23,0.34);
            border: 1px solid rgba(148,163,184,0.10);
        }

        .bulk-threshold {
            position: absolute;
            top: -3px;
            bottom: -3px;
            z-index: 2;
            border-left: 1px dashed;
            pointer-events: none;
        }

        .bulk-threshold-60 {
            left: 60%;
            border-color: rgba(245,158,11,0.66);
        }

        .bulk-threshold-80 {
            left: 80%;
            border-color: rgba(34,197,94,0.72);
        }

        .bulk-bar-fill {
            position: relative;
            z-index: 1;
            height: 100%;
            min-width: 2px;
            border-radius: 10px;
            background: linear-gradient(90deg, color-mix(in srgb, var(--candidate-color) 78%, white 22%), var(--candidate-color));
            box-shadow: 0 0 24px color-mix(in srgb, var(--candidate-color) 28%, transparent);
            transition: filter 0.2s ease, transform 0.2s ease;
        }

        .bulk-chart-row:hover .bulk-bar-fill {
            filter: brightness(1.15);
            transform: scaleY(1.06);
        }

        .bulk-score-box {
            color: white;
            text-align: right;
            font-size: 13px;
            font-weight: 950;
        }

        .bulk-score-box small {
            display: block;
            color: #70849e;
            font-size: 6.8px;
            font-weight: 900;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            margin-top: 1px;
        }

        .bulk-chart-note {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 12px 14px;
            margin-top: 14px;
            border-radius: 14px;
            color: #9fb0c8;
            background: rgba(2,6,23,0.24);
            border: 1px solid rgba(148,163,184,0.10);
            font-size: 8.8px;
            line-height: 1.5;
        }

        .bulk-chart-note-icon {
            width: 30px;
            height: 30px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border-radius: 10px;
            color: white;
            background: linear-gradient(145deg, #0891b2, #7c3aed);
        }

        @media (max-width: 900px) {
            .analysis-action-shell {
                grid-template-columns: 1fr;
            }

            .bulk-chart-scale,
            .bulk-chart-row {
                grid-template-columns: minmax(145px, 0.48fr) minmax(190px, 1fr) 58px;
                gap: 8px;
            }

            .bulk-intelligence-header {
                flex-direction: column;
            }
        }

    </style>
    """,
    unsafe_allow_html=True
)



def render_html(markup):
    """Render custom HTML safely without Markdown code-block formatting."""
    compact_html = re.sub(r"\s*\n\s*", " ", str(markup)).strip()
    st.markdown(
        compact_html,
        unsafe_allow_html=True
    )


# ============================================================
# APP HEADER
# ============================================================

render_html(
    """
    <div class="next-hero">
        <div class="next-hero-grid">
            <div>
                <div class="hero-live-row">
                    <div class="hero-live-badge">
                        <span class="hero-live-dot"></span>
                        AI Career Intelligence Online
                    </div>
                    <div class="hero-version-chip">Student + HR Workspace</div>
                </div>

                <div class="next-hero-title">
                    Turn every resume into a <span>career decision.</span>
                </div>

                <div class="next-hero-copy">
                    ResumeIQ combines exact skill evidence, semantic AI, resume-quality
                    checks, job-role intelligence, and premium reports inside one
                    explainable ATS workspace.
                </div>

                <div class="hero-action-grid">
                    <div class="hero-action-card">
                        <div class="hero-action-icon">⚡</div>
                        <div class="hero-action-title">Instant Resume Parsing</div>
                        <div class="hero-action-copy">Extract readable content, skills, and profile sections from PDF resumes.</div>
                    </div>
                    <div class="hero-action-card">
                        <div class="hero-action-icon">🧠</div>
                        <div class="hero-action-title">Dual AI Scoring</div>
                        <div class="hero-action-copy">Combine weighted skill evidence with contextual semantic matching.</div>
                    </div>
                    <div class="hero-action-card">
                        <div class="hero-action-icon">🏆</div>
                        <div class="hero-action-title">Decision-Ready Reports</div>
                        <div class="hero-action-copy">Generate role recommendations, rankings, CSV files, and polished PDFs.</div>
                    </div>
                </div>
            </div>

            <div class="ai-console">
                <div class="console-top">
                    <div class="console-title">AI Analysis Engine</div>
                    <div class="console-status">Ready</div>
                </div>

                <div class="console-orbit">
                    <div class="console-core">🎯</div>
                </div>

                <div class="signal-bars">
                    <span></span><span></span><span></span><span></span>
                    <span></span><span></span><span></span>
                </div>

                <div class="console-checks">
                    <div class="console-check">
                        <div class="console-check-label">Weighted Skill Intelligence</div>
                        <div class="console-check-value">70%</div>
                    </div>
                    <div class="console-check">
                        <div class="console-check-label">Semantic AI Intelligence</div>
                        <div class="console-check-value">30%</div>
                    </div>
                    <div class="console-check">
                        <div class="console-check-label">Reports and Recommendations</div>
                        <div class="console-check-value">Enabled</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div class="workflow-rail">
        <div class="workflow-step">
            <div class="workflow-step-number">01</div>
            <div>
                <div class="workflow-step-title">Choose a target</div>
                <div class="workflow-step-copy">Select a domain, skills, or job description.</div>
            </div>
        </div>
        <div class="workflow-step">
            <div class="workflow-step-number">02</div>
            <div>
                <div class="workflow-step-title">Upload resume</div>
                <div class="workflow-step-copy">Add one PDF or a complete HR candidate batch.</div>
            </div>
        </div>
        <div class="workflow-step">
            <div class="workflow-step-number">03</div>
            <div>
                <div class="workflow-step-title">Run AI analysis</div>
                <div class="workflow-step-copy">Measure skills, context, quality, and role fit.</div>
            </div>
        </div>
        <div class="workflow-step">
            <div class="workflow-step-number">04</div>
            <div>
                <div class="workflow-step-title">Make a decision</div>
                <div class="workflow-step-copy">Review gaps, recommendations, rankings, and reports.</div>
            </div>
        </div>
    </div>

    <div class="build-row">
        <div class="build-badge">
            <span class="pulse-dot"></span>
            Build 4.2 • Dashboard-Matched Bulk PDF Intelligence
        </div>
    </div>
    """
)

# ============================================================
# SKILL DATA
# ============================================================

skill_aliases = {
    "Python": ["python", "py"],
    "Java": ["java"],
    "C": [" c ", "c language", "c programming"],
    "C++": ["c++", "cpp"],
    "R": ["r programming", "r language"],

    "SQL": ["sql", "mysql", "postgresql", "sqlite", "sql server"],

    "Machine Learning": [
        "machine learning",
        "ml",
        "machine-learning",
        "supervised learning",
        "unsupervised learning"
    ],

    "Deep Learning": [
        "deep learning",
        "dl",
        "neural network",
        "cnn",
        "rnn"
    ],

    "Data Science": [
        "data science",
        "data scientist",
        "data-science"
    ],

    "Data Analysis": [
        "data analysis",
        "data analytics",
        "analytics"
    ],

    "Statistics": [
        "statistics",
        "statistical analysis",
        "stats"
    ],

    "Pandas": ["pandas"],
    "NumPy": ["numpy", "num py"],
    "Matplotlib": ["matplotlib"],
    "Seaborn": ["seaborn"],
    "Scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],

    "TensorFlow": ["tensorflow", "tensor flow"],
    "PyTorch": ["pytorch", "torch", "py torch"],

    "NLP": [
        "nlp",
        "natural language processing"
    ],

    "Generative AI": [
        "generative ai",
        "gen ai",
        "genai",
        "generative artificial intelligence"
    ],

    "Large Language Models": [
        "large language model",
        "large language models",
        "llm",
        "llms"
    ],

    "LLM": [
        "llm",
        "large language model"
    ],

    "LangChain": [
        "langchain"
    ],

    "Prompt Engineering": [
        "prompt engineering",
        "prompt design"
    ],

    "RAG": [
        "rag",
        "retrieval augmented generation",
        "retrieval-augmented generation"
    ],

    "Vector Database": [
        "vector database",
        "vector db",
        "embedding database"
    ],

    "Excel": [
        "excel",
        "microsoft excel",
        "ms excel"
    ],

    "Power BI": [
        "power bi",
        "powerbi",
        "power-bi"
    ],

    "Tableau": ["tableau"],

    "MongoDB": [
        "mongodb",
        "mongo db"
    ],

    "Django": ["django"],
    "Flask": ["flask"],

    "HTML": ["html"],
    "CSS": ["css"],

    "JavaScript": [
        "javascript",
        "java script",
        "js"
    ],

    "React": ["react"],
    "Angular": ["angular"],
    "Node.js": ["node.js", "node js"],

    "AWS": [
        "aws",
        "amazon web services"
    ],

    "Azure": ["azure"],
    "Docker": ["docker"],
    "Git": ["git"],
    "GitHub": ["github", "git hub"],

    "Communication": [
        "communication",
        "communication skills"
    ],

    "Problem Solving": [
        "problem solving",
        "problem-solving"
    ],

    "Data Visualization": [
        "data visualization",
        "data visualisation",
        "visualization"
    ]
}

skill_suggestions = {
    "Python": "Practice Python basics, functions, OOP, file handling, and data analysis.",
    "Java": "Learn OOP concepts, collections, exception handling, and JDBC.",
    "SQL": "Practice SELECT, WHERE, JOIN, GROUP BY, HAVING, and subqueries.",
    "Machine Learning": "Learn regression, classification, decision trees, and model evaluation.",
    "Deep Learning": "Learn neural networks, CNN, RNN, TensorFlow, and Keras basics.",
    "Data Science": "Learn data cleaning, EDA, statistics, machine learning, and model building.",
    "Data Analysis": "Practice data cleaning, Excel, SQL, Python, and visualization.",
    "Statistics": "Learn mean, median, probability, correlation, hypothesis testing, and regression.",
    "Pandas": "Practice data cleaning, filtering, grouping, merging, and analysis.",
    "NumPy": "Learn arrays, matrix operations, numerical operations, and indexing.",
    "Matplotlib": "Practice line charts, bar charts, scatter plots, and histograms.",
    "Seaborn": "Learn statistical visualization, heatmaps, pair plots, and distribution plots.",
    "Scikit-learn": "Learn preprocessing, train-test split, ML models, and accuracy metrics.",
    "TensorFlow": "Learn tensors, neural networks, model training, and deep learning workflows.",
    "PyTorch": "Learn tensors, neural networks, training loops, and deep learning models.",
    "NLP": "Learn text cleaning, tokenization, TF-IDF, sentiment analysis, and classification.",
    "Excel": "Practice formulas, pivot tables, charts, VLOOKUP, and dashboards.",
    "Power BI": "Learn dashboards, DAX, charts, reports, and data modeling.",
    "Tableau": "Practice interactive dashboards, calculated fields, and charts.",
    "MongoDB": "Learn collections, documents, CRUD operations, and queries.",
    "Django": "Learn models, views, templates, URLs, and database connection.",
    "Flask": "Learn routing, templates, APIs, and simple web app development.",
    "HTML": "Learn tags, forms, tables, links, images, and page structure.",
    "CSS": "Learn styling, layouts, flexbox, grid, and responsive design.",
    "JavaScript": "Learn variables, functions, DOM, events, and basic web logic.",
    "Git": "Learn commits, branches, merge, push, pull, and version control.",
    "GitHub": "Learn repositories, commits, branches, pull requests, and project hosting.",
    "AWS": "Learn cloud basics, EC2, S3, IAM, and deployment.",
    "Docker": "Learn containers, images, Dockerfile, and deployment basics.",
    "Communication": "Practice professional speaking, email writing, and interview explanation.",
    "Problem Solving": "Practice logical thinking, coding problems, and real-time project issues.",
    "Data Visualization": "Learn charts, dashboards, storytelling, Power BI, Tableau, and Matplotlib."
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def pdf_safe(text):
    text = str(text)
    replacements = {
        "₹": "Rs.",
        "–": "-",
        "—": "-",
        "→": "->",
        "✅": "",
        "❌": "",
        "📘": "",
        "📄": "",
        "🎯": "",
        "📌": "",
        "📊": "",
        "📈": "",
        "🚀": "",
        "🧑‍💼": "",
        "🎉": "",
        "⚠️": "",
        "🟢": "",
        "🟡": "",
        "🔴": "",
        "🧾": "",
        "💪": "",
        "💡": "",
        "🏆": "",
        "📋": "",
        "📝": "",
        "📂": "",
        "🥇": "",
        "☎": "",
        "✉": "",
        "📍": "",
        "🔗": "",
        "●": "-",
        "▪": "-",
        "►": "-",
        "": "-",
        "•": "-"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.encode("latin-1", "ignore").decode("latin-1")


def normalize_text(text):
    text = str(text).lower()
    text = text.replace("-", " ")
    text = re.sub(r"\s+", " ", text)
    return text


def extract_text_from_pdf(uploaded_pdf):
    """Extract readable text from an uploaded PDF using PyMuPDF."""
    try:
        uploaded_pdf.seek(0)
        pdf_bytes = uploaded_pdf.read()

        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        pages_text = []

        for page in document:
            page_text = page.get_text(
                "text",
                sort=True
            )

            if page_text:
                pages_text.append(page_text)

        document.close()
        uploaded_pdf.seek(0)

        return "\n".join(pages_text)

    except Exception as error:
        uploaded_pdf.seek(0)
        st.error(f"Unable to read PDF: {error}")
        return ""


def text_contains_skill(text, skill):
    """
    Detect skills accurately.

    Supports:
    - Machine Learning
    - MachineLearning
    - Power BI
    - PowerBI

    Avoids false matches such as CSS inside another word.
    """

    clean_text = normalize_text(text)

    # Create individual tokens from the resume text.
    tokens = re.findall(
        r"[a-z0-9+#.]+",
        clean_text
    )

    # Create compact token versions.
    # Example: "power-bi" becomes "powerbi".
    compact_tokens = {
        re.sub(r"[^a-z0-9+#]", "", token)
        for token in tokens
    }

    def matches_term(term):
        term_clean = normalize_text(term).strip()

        # Normal phrase matching.
        # Example: "machine learning"
        normal_pattern = (
            r"(?<![a-z0-9])"
            + re.escape(term_clean)
            + r"(?![a-z0-9])"
        )

        if re.search(normal_pattern, clean_text):
            return True

        # Joined-word matching.
        # Example: "machinelearning"
        compact_term = re.sub(
            r"[^a-z0-9+#]",
            "",
            term_clean
        )

        # Do not use compact matching for very short skills like C and R.
        if (
            len(compact_term) > 2
            and compact_term in compact_tokens
        ):
            return True

        return False

    # Check the main skill name.
    if matches_term(skill):
        return True

    # Check aliases such as ML, sklearn, PowerBI, etc.
    aliases = skill_aliases.get(skill, [])

    for alias in aliases:
        if matches_term(alias):
            return True

    return False


def extract_skills_from_text(text, skills):
    extracted = []

    for skill in skills:
        if text_contains_skill(text, skill):
            extracted.append(skill)

    return extracted


def detect_resume_sections(resume_text):
    resume_text_lower = resume_text.lower()

    resume_checks = {
        "Skills": ["skills", "technical skills", "programming"],
        "Projects": ["projects", "project"],
        "Education": ["education", "b.tech", "degree", "college", "university"],
        "Experience": ["experience", "internship", "intern"],
        "Certifications": ["certifications", "certificate", "nptel", "coursera", "udemy"],
        "Achievements": ["achievements", "awards", "qualified", "rank"],
        "LinkedIn": ["linkedin"],
        "Email": ["@", "gmail.com", "email"],
        "Phone Number": ["+91", "phone", "mobile", "contact"]
    }

    found_sections = []
    missing_sections = []

    for section, keywords in resume_checks.items():
        section_found = False

        for keyword in keywords:
            if keyword.lower() in resume_text_lower:
                section_found = True
                break

        if section_found:
            found_sections.append(section)
        else:
            missing_sections.append(section)

    resume_strength_score = (len(found_sections) / len(resume_checks)) * 100

    return found_sections, missing_sections, resume_strength_score


def calculate_match(found_skills, required_skills, resume_text="", selected_domain=None):
    matched_skills = []
    missing_skills = []

    obtained_weight = 0
    total_weight = 0

    found_skills_lower = [skill.lower() for skill in found_skills]

    for skill in required_skills:

        weight = 1

        if selected_domain in skill_weights:
            weight = skill_weights[selected_domain].get(skill, 1)

        total_weight += weight

        if (
            skill.lower() in found_skills_lower
            or (resume_text and text_contains_skill(resume_text, skill))
        ):
            matched_skills.append(skill)
            obtained_weight += weight
        else:
            missing_skills.append(skill)

    if total_weight == 0:
        ats_score = 0
    else:
        ats_score = (obtained_weight / total_weight) * 100

    return matched_skills, missing_skills, round(ats_score, 2)


def get_candidate_status(score):
    if score >= 80:
        return "Highly Suitable Candidate"
    elif score >= 60:
        return "Suitable Candidate"
    else:
        return "Not Suitable Candidate"


def get_job_recommendations(found_skills):
    recommendations = {}
    found_lower = [skill.lower() for skill in found_skills]

    for domain, skills in job_domains.items():
        matched = 0

        for skill in skills:
            if skill.lower() in found_lower:
                matched += 1

        score = (matched / len(skills)) * 100
        recommendations[domain] = round(score, 2)

    sorted_jobs = sorted(
        recommendations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_jobs


def get_improvement_suggestions(missing_sections, missing_skills, found_skills, resume_text):
    suggestions = []

    if "LinkedIn" in missing_sections:
        suggestions.append("Add your LinkedIn profile link.")

    if "Email" in missing_sections:
        suggestions.append("Add a professional email address.")

    if "Phone Number" in missing_sections:
        suggestions.append("Add your phone number.")

    if "Projects" in missing_sections:
        suggestions.append("Add at least 2 to 3 projects related to your domain.")

    if "Experience" in missing_sections:
        suggestions.append("Add internship, training, or project experience.")

    if "Certifications" in missing_sections:
        suggestions.append("Add certifications like NPTEL, Coursera, Udemy, or internship certificates.")

    if "Achievements" in missing_sections:
        suggestions.append("Add academic achievements, coding achievements, or competition results.")

    for skill in missing_skills:
        if skill in skill_suggestions:
            suggestions.append(f"Improve {skill}: {skill_suggestions[skill]}")
        else:
            suggestions.append(f"Learn {skill} from basics and build one small project using it.")

    if "GitHub" not in found_skills:
        suggestions.append("Add a GitHub profile link to show your projects.")

    if len(resume_text.split()) < 250:
        suggestions.append("Resume content is short. Add more details about projects, skills, and achievements.")

    return suggestions


def short_candidate_name(file_name, limit=28):
    name = file_name.replace(".pdf", "")
    name = name.replace("_", " ")

    if len(name) > limit:
        name = name[:limit] + "..."

    return name



def calculate_semantic_match(
    resume_text,
    selected_domain,
    required_skills,
    job_description=""
):
    """
    Calculate AI semantic similarity between the resume
    and the selected job requirements.
    """

    if not resume_text.strip():
        return 0.0

    # Use the job description when HR provides one.
    if job_description.strip():
        target_text = job_description.strip()

    else:
        role_name = selected_domain or "Target Job Role"
        skills_text = ", ".join(required_skills)

        target_text = (
            f"Job Role: {role_name}. "
            f"Required Skills: {skills_text}."
        )

    try:
        semantic_score = calculate_similarity(
            resume_text,
            target_text
        )

        # Keep the score between 0 and 100.
        semantic_score = max(
            0.0,
            min(100.0, float(semantic_score))
        )

        return round(semantic_score, 2)

    except Exception:
        return 0.0


def analyze_resume_file(
    resume_file,
    required_skills,
    selected_domain=None,
    job_description=""
):
    resume_text = extract_text_from_pdf(resume_file)

    found_skills = extract_skills_from_text(
        resume_text,
        skills_list
    )

    found_sections, missing_sections, resume_strength_score = detect_resume_sections(
        resume_text
    )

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

    final_ats_score = round(
        (ats_score * 0.70)
        + (semantic_score * 0.30),
        2
    )

    candidate_status = get_candidate_status(final_ats_score)
    sorted_jobs = get_job_recommendations(found_skills)

    if sorted_jobs:
        top_role = sorted_jobs[0][0]
        top_role_score = sorted_jobs[0][1]
    else:
        top_role = "N/A"
        top_role_score = 0

    return {
        "resume_text": resume_text,
        "found_skills": found_skills,
        "found_sections": found_sections,
        "missing_sections": missing_sections,
        "resume_strength_score": resume_strength_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "ats_score": ats_score,
        "semantic_score": semantic_score,
        "final_ats_score": final_ats_score,
        "candidate_status": candidate_status,
        "sorted_jobs": sorted_jobs,
        "top_role": top_role,
        "top_role_score": top_role_score
    }


# ============================================================
# BEAUTIFUL CHART FUNCTIONS
# ============================================================

def create_pie_chart(matched_count, missing_count, dark=True):
    labels = ["Matched", "Missing"]
    values = [matched_count, missing_count]
    colors = ["#22c55e", "#ef4444"]

    fig, ax = plt.subplots(figsize=(3.2, 2.6))

    if dark:
        fig.patch.set_facecolor("#0f172a")
        ax.set_facecolor("#0f172a")
        text_color = "white"
    else:
        fig.patch.set_facecolor("white")
        ax.set_facecolor("white")
        text_color = "black"

    if sum(values) > 0:
        wedges, texts, autotexts = ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            colors=colors,
            wedgeprops={"linewidth": 2, "edgecolor": "#0f172a" if dark else "white"},
            textprops={"fontsize": 8, "color": text_color}
        )

        for autotext in autotexts:
            autotext.set_fontweight("bold")

        ax.axis("equal")
        ax.set_title("Skill Count Match", fontsize=10, color=text_color, fontweight="bold")

    plt.tight_layout()
    return fig


def create_job_chart(job_names, job_scores, dark=True, max_roles=13):
    """
    Create a dashboard-style static role chart for PDF reports.

    PDF files cannot preserve browser hover interactions, but this chart
    mirrors the dashboard design: rank badges, role and priority labels,
    rounded multicolour bars, score labels, and 60%/80% threshold markers.
    """

    chart_data = sorted(
        [(str(role), float(score)) for role, score in zip(job_names, job_scores)],
        key=lambda item: item[1],
        reverse=True
    )[:max_roles]

    if not chart_data:
        chart_data = [("No role recommendations", 0.0)]

    role_count = len(chart_data)

    palette = [
        "#a78bfa", "#22c55e", "#38bdf8", "#f59e0b",
        "#fb7185", "#14b8a6", "#818cf8", "#f97316",
        "#94a3b8", "#ec4899", "#06b6d4", "#84cc16",
        "#eab308"
    ]

    if dark:
        figure_bg = "#071426"
        panel_bg = "#0b1b31"
        track_bg = "#10313b"
        track_edge = "#1b4954"
        text_color = "#f8fafc"
        muted_color = "#94a3b8"
        badge_color = "#4f46e5"
        border_color = "#203a5b"
    else:
        figure_bg = "#eef4fb"
        panel_bg = "#ffffff"
        track_bg = "#e2e8f0"
        track_edge = "#cbd5e1"
        text_color = "#0f172a"
        muted_color = "#64748b"
        badge_color = "#4f46e5"
        border_color = "#cbd5e1"

    # The aspect ratio is selected to fit all supported roles on one A4 page.
    figure_height = max(6.2, 0.46 * role_count + 2.6)
    fig = plt.figure(figsize=(11.4, figure_height), facecolor=figure_bg)

    panel = FancyBboxPatch(
        (0.018, 0.025),
        0.964,
        0.95,
        transform=fig.transFigure,
        boxstyle="round,pad=0.012,rounding_size=0.025",
        facecolor=panel_bg,
        edgecolor=border_color,
        linewidth=1.15,
        zorder=-10
    )
    fig.patches.append(panel)

    # Leave room above the plot for the title, subtitle and priority legend.
    ax = fig.add_axes([0.055, 0.09, 0.89, 0.68])
    ax.set_facecolor("none")
    ax.set_xlim(-43, 114)
    ax.set_ylim(role_count - 0.48, -0.72)

    # Dashboard-style title area.
    fig.text(
        0.055,
        0.925,
        "ROLE RECOMMENDATION INTELLIGENCE",
        color="#22d3ee" if dark else "#0891b2",
        fontsize=8.6,
        fontweight="bold"
    )
    fig.text(
        0.055,
        0.875,
        "Recommended Role Match Scores",
        color=text_color,
        fontsize=16,
        fontweight="bold"
    )
    fig.text(
        0.055,
        0.835,
        "A static PDF version of the interactive dashboard ranking.",
        color=muted_color,
        fontsize=8.5
    )
    fig.text(
        0.90,
        0.905,
        f"{role_count} roles displayed",
        ha="right",
        va="center",
        color="#dcfce7" if dark else "#166534",
        fontsize=8,
        fontweight="bold",
        bbox={
            "boxstyle": "round,pad=0.55",
            "facecolor": "#143d3a" if dark else "#dcfce7",
            "edgecolor": "#236d62" if dark else "#86efac",
            "linewidth": 0.8
        }
    )

    legend_items = [
        ("High: 80% and above", "#22c55e"),
        ("Medium: 60% to 79.99%", "#f59e0b"),
        ("Low: below 60%", "#ef4444")
    ]
    legend_x = [0.055, 0.245, 0.475]

    for x, (label, color) in zip(legend_x, legend_items):
        fig.text(
            x,
            0.792,
            f"●  {label}",
            color=text_color,
            fontsize=7.6,
            fontweight="bold",
            bbox={
                "boxstyle": "round,pad=0.48",
                "facecolor": "#10243d" if dark else "#f8fafc",
                "edgecolor": border_color,
                "linewidth": 0.7
            }
        )
        # Colour only the bullet by overlaying it.
        fig.text(x + 0.002, 0.792, "●", color=color, fontsize=8.4, fontweight="bold")

    # Scale at the top, matching the dashboard chart.
    ax.xaxis.set_ticks_position("top")
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.tick_params(
        axis="x",
        colors=muted_color,
        labelsize=7.6,
        length=0,
        pad=7
    )
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)

    # Column labels.
    ax.text(
        -42,
        -0.52,
        "Recommended role",
        color=muted_color,
        fontsize=7.2,
        fontweight="bold",
        va="bottom"
    )
    ax.text(
        111,
        -0.52,
        "Score",
        color=muted_color,
        fontsize=7.2,
        fontweight="bold",
        ha="right",
        va="bottom"
    )

    # Priority threshold markers.
    ax.axvline(60, color="#f59e0b", linestyle=(0, (4, 4)), linewidth=1.0, alpha=0.78, zorder=1)
    ax.axvline(80, color="#22c55e", linestyle=(0, (4, 4)), linewidth=1.0, alpha=0.82, zorder=1)

    for rank, (role, raw_score) in enumerate(chart_data, start=1):
        score = max(0.0, min(100.0, float(raw_score)))
        y = rank - 1
        color = palette[(rank - 1) % len(palette)]

        if score >= 80:
            priority = "High priority"
            priority_color = "#4ade80"
        elif score >= 60:
            priority = "Medium priority"
            priority_color = "#facc15"
        else:
            priority = "Low priority"
            priority_color = "#fb7185"

        # Rank badge.
        rank_badge = FancyBboxPatch(
            (-41.8, y - 0.28),
            4.55,
            0.56,
            boxstyle="round,pad=0.02,rounding_size=0.17",
            facecolor=badge_color,
            edgecolor="#6366f1",
            linewidth=0.75,
            zorder=4
        )
        ax.add_patch(rank_badge)
        ax.text(
            -39.52,
            y,
            f"{rank:02d}",
            ha="center",
            va="center",
            color="#ffffff",
            fontsize=7.2,
            fontweight="bold",
            zorder=5
        )

        # Role and priority text.
        display_role = role if len(role) <= 27 else role[:25] + "..."
        ax.text(
            -35.5,
            y - 0.10,
            display_role,
            color=text_color,
            fontsize=8.2,
            fontweight="bold",
            va="center",
            zorder=5
        )
        ax.text(
            -35.5,
            y + 0.17,
            priority,
            color=priority_color,
            fontsize=6.3,
            fontweight="bold",
            va="center",
            zorder=5
        )

        # Rounded full-width track.
        track = FancyBboxPatch(
            (0, y - 0.245),
            100,
            0.49,
            boxstyle="round,pad=0.02,rounding_size=0.20",
            facecolor=track_bg,
            edgecolor=track_edge,
            linewidth=0.8,
            zorder=2
        )
        ax.add_patch(track)

        # Rounded score bar. Keep a tiny visible value for 0% roles.
        visible_width = max(score, 0.28)
        bar = FancyBboxPatch(
            (0, y - 0.245),
            visible_width,
            0.49,
            boxstyle="round,pad=0.02,rounding_size=0.20",
            facecolor=color,
            edgecolor=color,
            linewidth=0.5,
            alpha=0.98,
            zorder=3
        )
        ax.add_patch(bar)

        # Score and match label at the right.
        ax.text(
            111,
            y - 0.08,
            f"{score:.1f}%",
            color=text_color,
            fontsize=8.1,
            fontweight="bold",
            ha="right",
            va="center",
            zorder=5
        )
        ax.text(
            111,
            y + 0.18,
            "MATCH",
            color=muted_color,
            fontsize=5.7,
            fontweight="bold",
            ha="right",
            va="center",
            zorder=5
        )

    fig.text(
        0.055,
        0.045,
        "Gold dashed marker: 60% medium-priority threshold.  Green dashed marker: 80% high-priority threshold.",
        color=muted_color,
        fontsize=7.2
    )

    return fig


def render_interactive_job_chart(sorted_jobs, max_roles=8):
    """Render a reliable interactive HTML role chart with no extra library."""

    clean_jobs = sorted(
        [(str(role), float(score)) for role, score in sorted_jobs],
        key=lambda item: item[1],
        reverse=True
    )[:max_roles]

    if not clean_jobs:
        clean_jobs = [("No role recommendations", 0.0)]

    palette = [
        "#8b5cf6", "#22c55e", "#38bdf8", "#f59e0b",
        "#fb7185", "#14b8a6", "#818cf8", "#f97316",
        "#64748b", "#ec4899", "#06b6d4", "#84cc16",
        "#eab308"
    ]

    rows = []

    for rank, (role, score) in enumerate(clean_jobs, start=1):
        score = max(0.0, min(100.0, float(score)))

        if score >= 80:
            priority = "High"
            priority_class = "priority-high"
        elif score >= 60:
            priority = "Medium"
            priority_class = "priority-medium"
        else:
            priority = "Low"
            priority_class = "priority-low"

        color = palette[(rank - 1) % len(palette)]
        role_text = html.escape(role)
        tooltip = html.escape(
            f"Rank {rank} | {role} | Match {score:.2f}% | {priority} priority"
        )

        rows.append(
            f'<div class="role-chart-row" title="{tooltip}">'
            f'<div class="role-chart-name-wrap">'
            f'<div class="role-chart-rank">{rank:02d}</div>'
            f'<div><div class="role-chart-name">{role_text}</div>'
            f'<div class="role-chart-priority {priority_class}">{priority} priority</div></div>'
            f'</div>'
            f'<div class="role-chart-track">'
            f'<div class="role-chart-fill" style="width:{score:.2f}%;--role-color:{color};"></div>'
            f'</div>'
            f'<div class="role-chart-score">{score:.1f}%<small>match</small></div>'
            f'</div>'
        )

    chart_html = (
        '<div class="role-intelligence-shell">'
        '<div class="role-intelligence-header">'
        '<div>'
        '<div class="role-intelligence-eyebrow">Interactive Role Intelligence</div>'
        '<div class="role-intelligence-title">Recommended Role Match Scores</div>'
        '<div class="role-intelligence-copy">Move the pointer over any role to highlight it and view the complete rank, score, and priority.</div>'
        '</div>'
        f'<div class="role-intelligence-badge">{len(clean_jobs)} roles displayed</div>'
        '</div>'
        '<div class="role-chart-legend">'
        '<div class="role-chart-legend-item"><span class="role-chart-legend-dot legend-high"></span>High: 80% and above</div>'
        '<div class="role-chart-legend-item"><span class="role-chart-legend-dot legend-medium"></span>Medium: 60% to 79.99%</div>'
        '<div class="role-chart-legend-item"><span class="role-chart-legend-dot legend-low"></span>Low: below 60%</div>'
        '</div>'
        '<div class="role-chart-scale">'
        '<div>Recommended role</div>'
        '<div class="role-chart-scale-values"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span><span>100</span></div>'
        '<div style="text-align:right;">Score</div>'
        '</div>'
        '<div class="role-chart-scroll">'
        + ''.join(rows)
        + '</div>'
        '<div class="role-chart-note">'
        '<div class="role-chart-note-icon">💡</div>'
        '<div>The dashed gold marker represents the 60% medium-priority threshold. The dashed green marker represents the 80% high-priority threshold.</div>'
        '</div>'
        '</div>'
    )

    render_html(chart_html)



def create_bulk_chart(bulk_results, dark=True):
    """
    Create a static PDF-safe snapshot that closely matches the interactive
    HR Visual Comparison dashboard. PDF files cannot keep browser hover
    effects, but the colors, ranking, status, role details, score scale,
    and 60%/80% threshold markers are preserved.
    """
    if not bulk_results:
        fig, ax = plt.subplots(figsize=(11.6, 4.8))
        fig.patch.set_facecolor("#071525")
        ax.set_facecolor("#071525")
        ax.axis("off")
        ax.text(
            0.5,
            0.5,
            "No candidate results are available.",
            ha="center",
            va="center",
            color="white",
            fontsize=15,
            fontweight="bold"
        )
        return fig

    palette = [
        "#a855f7",
        "#22c55e",
        "#38bdf8",
        "#f59e0b",
        "#fb7185",
        "#14b8a6",
        "#818cf8",
        "#f97316",
        "#94a3b8",
        "#ec4899",
        "#eab308",
        "#06b6d4",
        "#8b5cf6",
        "#10b981"
    ]

    chart_rows = sorted(
        bulk_results,
        key=lambda row: float(row.get("ATS Score", 0.0)),
        reverse=True
    )

    row_count = len(chart_rows)
    fig_height = max(4.8, 2.0 + row_count * 0.78)

    fig = plt.figure(
        figsize=(11.6, fig_height),
        facecolor="#071525"
    )

    ax = fig.add_axes(
        [0.045, 0.15, 0.91, 0.64],
        facecolor="#071525"
    )

    ax.set_xlim(-43, 110)
    ax.set_ylim(-0.7, row_count - 0.3)
    ax.invert_yaxis()

    # Dashboard-style heading.
    fig.text(
        0.055,
        0.94,
        "INTERACTIVE CANDIDATE INTELLIGENCE",
        color="#67e8f9",
        fontsize=9,
        fontweight="bold"
    )

    fig.text(
        0.055,
        0.885,
        "Final ATS Comparison",
        color="white",
        fontsize=21,
        fontweight="bold"
    )

    fig.text(
        0.055,
        0.84,
        "Dashboard-style snapshot with separate candidate colors, rank, status, strongest role, and ATS thresholds.",
        color="#9fb0c8",
        fontsize=8.5
    )

    fig.text(
        0.885,
        0.90,
        f"{row_count} candidates",
        ha="center",
        va="center",
        color="#bbf7d0",
        fontsize=8.5,
        fontweight="bold",
        bbox={
            "boxstyle": "round,pad=0.55",
            "facecolor": "#12362f",
            "edgecolor": "#28634e",
            "linewidth": 0.8
        }
    )

    # Priority legend.
    legend_y = 0.79
    legend_x = 0.055

    for legend_color, legend_label in [
        ("#22c55e", "80% and above"),
        ("#f59e0b", "60% to 79.99%"),
        ("#ef4444", "Below 60%")
    ]:
        fig.text(
            legend_x,
            legend_y,
            "●",
            color=legend_color,
            fontsize=10,
            va="center"
        )
        fig.text(
            legend_x + 0.017,
            legend_y,
            legend_label,
            color="#cbd5e1",
            fontsize=8,
            va="center"
        )
        legend_x += 0.145

    fig.text(
        legend_x,
        legend_y,
        "Each candidate uses a separate bar color",
        color="#cbd5e1",
        fontsize=8,
        va="center",
        bbox={
            "boxstyle": "round,pad=0.35",
            "facecolor": "#0a1a2c",
            "edgecolor": "#23364a",
            "linewidth": 0.5
        }
    )

    # Score scale and thresholds.
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.xaxis.tick_top()
    ax.tick_params(
        axis="x",
        colors="#70849e",
        labelsize=7.5,
        pad=6,
        length=0
    )
    ax.set_yticks([])

    for grid_value in [0, 20, 40, 60, 80, 100]:
        ax.axvline(
            grid_value,
            color="#294056",
            linewidth=0.6,
            linestyle=":",
            alpha=0.60,
            zorder=0
        )

    ax.axvline(
        60,
        color="#f59e0b",
        linewidth=1.1,
        linestyle=(0, (4, 4)),
        alpha=0.75,
        zorder=2
    )

    ax.axvline(
        80,
        color="#22c55e",
        linewidth=1.1,
        linestyle=(0, (4, 4)),
        alpha=0.78,
        zorder=2
    )

    for index, result in enumerate(chart_rows):
        y_position = index
        score = max(
            0.0,
            min(100.0, float(result.get("ATS Score", 0.0)))
        )
        candidate_color = palette[index % len(palette)]
        status = str(result.get("Status", "Not Available"))
        top_role = str(result.get("Top Role", "N/A"))

        if status == "Highly Suitable Candidate":
            status_color = "#4ade80"
            status_label = "Highly Suitable"
        elif status == "Suitable Candidate":
            status_color = "#fbbf24"
            status_label = "Suitable"
        else:
            status_color = "#fb7185"
            status_label = "Needs Improvement"

        # Complete row card.
        ax.add_patch(
            FancyBboxPatch(
                (-42, y_position - 0.31),
                149,
                0.62,
                boxstyle="round,pad=0.02,rounding_size=0.14",
                facecolor="#0d2035",
                edgecolor="#1f3a55",
                linewidth=0.7,
                zorder=0.5
            )
        )

        # Rank badge.
        ax.add_patch(
            FancyBboxPatch(
                (-40.4, y_position - 0.21),
                5.4,
                0.42,
                boxstyle="round,pad=0.02,rounding_size=0.12",
                facecolor="#4f46e5",
                edgecolor="#6d5dfc",
                linewidth=0.6,
                zorder=3
            )
        )

        ax.text(
            -37.7,
            y_position,
            f"{index + 1:02d}",
            ha="center",
            va="center",
            color="white",
            fontsize=7.5,
            fontweight="bold",
            zorder=4
        )

        candidate_name = short_candidate_name(
            result.get("Candidate File", "Candidate"),
            limit=27
        )

        ax.text(
            -33.4,
            y_position - 0.07,
            candidate_name,
            ha="left",
            va="center",
            color="white",
            fontsize=8.5,
            fontweight="bold",
            zorder=4
        )

        ax.text(
            -33.4,
            y_position + 0.13,
            status_label,
            ha="left",
            va="center",
            color=status_color,
            fontsize=6.5,
            fontweight="bold",
            zorder=4
        )

        ax.text(
            -20.8,
            y_position + 0.13,
            "•",
            ha="left",
            va="center",
            color="#64748b",
            fontsize=6.5,
            zorder=4
        )

        ax.text(
            -19.5,
            y_position + 0.13,
            top_role,
            ha="left",
            va="center",
            color="#94a3b8",
            fontsize=6.5,
            zorder=4
        )

        # Score track.
        ax.add_patch(
            FancyBboxPatch(
                (0, y_position - 0.17),
                100,
                0.34,
                boxstyle="round,pad=0.02,rounding_size=0.13",
                facecolor="#0b2a31",
                edgecolor="#1b4650",
                linewidth=0.6,
                zorder=1
            )
        )

        # Candidate-specific score bar.
        ax.add_patch(
            FancyBboxPatch(
                (0, y_position - 0.17),
                score,
                0.34,
                boxstyle="round,pad=0.02,rounding_size=0.13",
                facecolor=candidate_color,
                edgecolor=candidate_color,
                linewidth=0,
                zorder=2
            )
        )

        ax.text(
            106.5,
            y_position,
            f"{score:.1f}%",
            ha="right",
            va="center",
            color="white",
            fontsize=9,
            fontweight="bold",
            zorder=4
        )

    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.text(
        0.055,
        0.06,
        "Gold dashed marker = 60% medium-priority threshold. Green dashed marker = 80% high-priority threshold.",
        color="#9fb0c8",
        fontsize=8
    )

    return fig


def save_chart_to_temp(fig):
    temp_path = tempfile.NamedTemporaryFile(delete=False, suffix=".png").name
    fig.savefig(temp_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return temp_path


# ============================================================
# CSV REPORT FUNCTIONS
# ============================================================

def create_single_csv_report(
    user_type,
    requirement_type,
    final_ats_score,
    ats_score,
    semantic_score,
    resume_strength_score,
    candidate_status,
    found_sections,
    missing_sections,
    found_skills,
    required_skills,
    matched_skills,
    missing_skills,
    top_3_jobs,
    sorted_jobs,
    job_description,
    improvement_suggestions
):
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "User Type",
        "Requirement Type",
        "Final ATS Score",
        "Weighted Skill Score",
        "Semantic AI Score",
        "Section Completeness",
        "Candidate Status",
        "Found Sections",
        "Missing Sections",
        "Extracted Skills",
        "Required Skills",
        "Matched Skills",
        "Missing Skills",
        "Top 3 Recommended Roles",
        "All Job Recommendations",
        "Job Description",
        "Resume Improvement Suggestions"
    ])

    top_3_text = " | ".join([f"{job}: {score}%" for job, score in top_3_jobs])
    all_jobs_text = " | ".join([f"{job}: {score}%" for job, score in sorted_jobs])

    writer.writerow([
        user_type,
        requirement_type,
        f"{final_ats_score:.2f}%",
        f"{ats_score:.2f}%",
        f"{semantic_score:.2f}%",
        f"{resume_strength_score:.2f}%",
        candidate_status,
        ", ".join(found_sections),
        ", ".join(missing_sections) if missing_sections else "No important sections missing",
        ", ".join(found_skills),
        ", ".join(required_skills),
        ", ".join(matched_skills),
        ", ".join(missing_skills),
        top_3_text,
        all_jobs_text,
        job_description if job_description else "N/A",
        " | ".join(improvement_suggestions) if improvement_suggestions else "No major improvements needed"
    ])

    return output.getvalue().encode("utf-8")


def create_bulk_csv_report(bulk_results):
    output = io.StringIO()

    fieldnames = [
        "Candidate File",
        "Final ATS Score",
        "Weighted Skill Score",
        "Semantic AI Score",
        "Section Completeness",
        "Status",
        "Matched Skills",
        "Missing Skills",
        "Top Role",
        "Top Role Match",
        "Found Sections",
        "Missing Sections"
    ]

    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()

    for row in bulk_results:
        writer.writerow({
            "Candidate File": row["Candidate File"],
            "Final ATS Score": row["ATS Score"],
            "Weighted Skill Score": row["Weighted Skill Score"],
            "Semantic AI Score": row["Semantic AI Score"],
            "Section Completeness": row["Resume Strength"],
            "Status": row["Status"],
            "Matched Skills": row["Matched Skills"],
            "Missing Skills": row["Missing Skills"],
            "Top Role": row["Top Role"],
            "Top Role Match": row["Top Role Match"],
            "Found Sections": row["Found Sections"],
            "Missing Sections": row["Missing Sections"]
        })

    return output.getvalue().encode("utf-8")


# ============================================================
# PREMIUM PDF FUNCTIONS
# ============================================================

class PremiumPDF(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_margins(14, 14, 14)
        self.set_auto_page_break(auto=True, margin=16)

    def footer(self):
        self.set_y(-13)
        self.set_draw_color(226, 232, 240)
        self.line(14, self.get_y(), 196, self.get_y())
        self.set_y(-10.5)
        self.set_font("Arial", "", 7.5)
        self.set_text_color(100, 116, 139)
        self.cell(91, 6, "ResumeIQ ATS Intelligence", align="L")
        self.cell(91, 6, f"Page {self.page_no()}", align="R")


def pdf_add_header(pdf, title, subtitle=""):
    """Add a clean report header and position the body cursor."""
    pdf.set_fill_color(10, 22, 43)
    pdf.rect(0, 0, 210, 35, "F")

    pdf.set_fill_color(37, 99, 235)
    pdf.rect(0, 32, 210, 3, "F")

    pdf.set_fill_color(109, 93, 252)
    pdf.rect(0, 32, 72, 3, "F")

    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", "B", 18)
    pdf.set_xy(14, 8.5)
    pdf.cell(182, 8, pdf_safe(title), align="L")

    if subtitle:
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(191, 219, 254)
        pdf.set_xy(14, 21)
        pdf.cell(182, 5, pdf_safe(subtitle), align="L")

    pdf.set_y(43)


def pdf_continue_page(pdf, title="ResumeIQ ATS Report", subtitle="Continued"):
    pdf.add_page()
    pdf_add_header(pdf, title, subtitle)


def pdf_ensure_space(pdf, needed_height, title="ResumeIQ ATS Report", subtitle="Continued"):
    if pdf.get_y() + needed_height > 276:
        pdf_continue_page(pdf, title, subtitle)


def pdf_wrap_count(pdf, text, width):
    """Estimate the number of left-aligned lines required for text."""
    words = pdf_safe(text).split()

    if not words:
        return 1

    lines = 1
    current = ""

    for word in words:
        candidate = word if not current else current + " " + word

        if pdf.get_string_width(candidate) <= width:
            current = candidate
        else:
            lines += 1
            current = word

    return lines


def pdf_section_title(pdf, title, accent=(37, 99, 235)):
    pdf_ensure_space(pdf, 15)
    pdf.ln(2)
    y = pdf.get_y()

    pdf.set_fill_color(241, 245, 249)
    pdf.set_draw_color(203, 213, 225)
    pdf.rect(14, y, 182, 10, "DF")

    pdf.set_fill_color(*accent)
    pdf.rect(14, y, 3, 10, "F")

    pdf.set_xy(21, y + 2.4)
    pdf.set_font("Arial", "B", 10.5)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(171, 5, pdf_safe(title), ln=True)
    pdf.set_y(y + 13)


def pdf_paragraph(pdf, text, font_size=9, line_height=5.2, indent=0):
    clean_text = clean_pdf_text(text)

    if not clean_text:
        return

    pdf.set_font("Arial", "", font_size)
    pdf.set_text_color(51, 65, 85)
    pdf.set_x(14 + indent)
    pdf.multi_cell(182 - indent, line_height, clean_text, align="L")


def pdf_bullet_list(pdf, items, empty_text="No data available.", font_size=8.8):
    values = items if items else [empty_text]

    for item in values:
        text = clean_pdf_text(item)
        pdf.set_font("Arial", "", font_size)
        line_count = pdf_wrap_count(pdf, text, 173)
        needed = max(7, line_count * 4.9 + 2)
        pdf_ensure_space(pdf, needed)

        y = pdf.get_y() + 1.3
        pdf.set_fill_color(37, 99, 235)
        pdf.rect(16, y + 1.2, 2.1, 2.1, "F")

        pdf.set_xy(21, y)
        pdf.set_text_color(51, 65, 85)
        pdf.multi_cell(173, 4.9, text, align="L")
        pdf.ln(0.5)


def pdf_metric_cards(pdf, cards):
    y = pdf.get_y()
    x_start = 14
    gap = 3
    card_w = (182 - (gap * 3)) / 4
    card_h = 24

    colors = [
        (37, 99, 235),
        (5, 150, 105),
        (124, 58, 237),
        (234, 88, 12)
    ]

    for index, (label, value) in enumerate(cards):
        x = x_start + index * (card_w + gap)
        r, g, b = colors[index % len(colors)]

        pdf.set_fill_color(r, g, b)
        pdf.set_draw_color(r, g, b)
        pdf.rect(x, y, card_w, card_h, "DF")

        pdf.set_xy(x + 3, y + 4)
        pdf.set_font("Arial", "B", 7.4)
        pdf.set_text_color(224, 242, 254)
        pdf.cell(card_w - 6, 4, pdf_safe(label), ln=True)

        pdf.set_xy(x + 3, y + 12)
        pdf.set_font("Arial", "B", 13)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(card_w - 6, 6, pdf_safe(value), ln=True)

    pdf.set_y(y + card_h + 7)


def pdf_status_banner(pdf, candidate_status, final_score):
    if candidate_status == "Highly Suitable Candidate":
        bg = (220, 252, 231)
        border = (74, 222, 128)
        text_color = (21, 128, 61)
    elif candidate_status == "Suitable Candidate":
        bg = (254, 243, 199)
        border = (251, 191, 36)
        text_color = (146, 64, 14)
    else:
        bg = (254, 226, 226)
        border = (248, 113, 113)
        text_color = (185, 28, 28)

    pdf_ensure_space(pdf, 18)
    y = pdf.get_y()
    pdf.set_fill_color(*bg)
    pdf.set_draw_color(*border)
    pdf.rect(14, y, 182, 14, "DF")

    pdf.set_xy(18, y + 3.2)
    pdf.set_font("Arial", "B", 9.5)
    pdf.set_text_color(*text_color)
    pdf.cell(120, 5, pdf_safe(candidate_status))

    pdf.set_xy(145, y + 3.2)
    pdf.set_font("Arial", "B", 10.5)
    pdf.cell(47, 5, pdf_safe(f"Final ATS {final_score:.2f}%"), align="R")
    pdf.set_y(y + 18)


def pdf_candidate_summary(pdf, uploaded_file_name, user_type, selected_domain,
                          requirement_type, found_count, missing_count):
    """Create a compact, well-aligned candidate information panel."""
    file_text = clean_pdf_text(uploaded_file_name)
    file_lines = pdf_wrap_count(pdf, file_text, 142)
    file_h = max(13, 7 + file_lines * 4.6)

    y = pdf.get_y()
    pdf.set_fill_color(248, 250, 252)
    pdf.set_draw_color(226, 232, 240)
    pdf.rect(14, y, 182, file_h, "DF")

    pdf.set_xy(18, y + 3)
    pdf.set_font("Arial", "B", 7.4)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(30, 4, "CANDIDATE FILE")

    pdf.set_xy(49, y + 3)
    pdf.set_font("Arial", "B", 8.8)
    pdf.set_text_color(15, 23, 42)
    pdf.multi_cell(142, 4.6, file_text, align="L")
    pdf.set_y(y + file_h + 3)

    rows = [
        ("Workspace", user_type, "Target Domain", selected_domain or "N/A"),
        ("Requirement", requirement_type, "Skills Found", str(found_count)),
        ("Analysis Type", "AI + Weighted ATS", "Missing Skills", str(missing_count))
    ]

    label_w = 25
    value_w = 61
    row_h = 11

    for left_label, left_value, right_label, right_value in rows:
        pdf_ensure_space(pdf, row_h + 2)
        y = pdf.get_y()

        pdf.set_fill_color(248, 250, 252)
        pdf.set_draw_color(226, 232, 240)
        pdf.rect(14, y, 89.5, row_h, "DF")
        pdf.rect(106.5, y, 89.5, row_h, "DF")

        pdf.set_xy(18, y + 2)
        pdf.set_font("Arial", "B", 7.1)
        pdf.set_text_color(100, 116, 139)
        pdf.cell(label_w, 4, pdf_safe(left_label.upper()))

        pdf.set_xy(43, y + 2)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(30, 41, 59)
        pdf.cell(value_w, 4, pdf_safe(left_value))

        pdf.set_xy(110.5, y + 2)
        pdf.set_font("Arial", "B", 7.1)
        pdf.set_text_color(100, 116, 139)
        pdf.cell(label_w, 4, pdf_safe(right_label.upper()))

        pdf.set_xy(137, y + 2)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(30, 41, 59)
        pdf.cell(55, 4, pdf_safe(right_value), align="R")

        pdf.set_y(y + row_h + 2)


def pdf_top_role_cards(pdf, top_roles, start_x, start_y, width=92):
    colors = [
        ((254, 243, 199), (146, 64, 14)),
        ((219, 234, 254), (30, 64, 175)),
        ((243, 232, 255), (107, 33, 168))
    ]

    card_h = 17
    gap = 3

    for index, (role, score) in enumerate(top_roles[:3], start=1):
        y = start_y + (index - 1) * (card_h + gap)
        fill, text_color = colors[index - 1]

        pdf.set_fill_color(*fill)
        pdf.set_draw_color(226, 232, 240)
        pdf.rect(start_x, y, width, card_h, "DF")

        pdf.set_xy(start_x + 4, y + 3)
        pdf.set_font("Arial", "B", 7.2)
        pdf.set_text_color(*text_color)
        pdf.cell(width - 8, 4, pdf_safe(f"#{index} RECOMMENDED ROLE"))

        pdf.set_xy(start_x + 4, y + 8.5)
        pdf.set_font("Arial", "B", 9)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(width - 34, 5, pdf_safe(role))

        pdf.set_xy(start_x + width - 30, y + 8.5)
        pdf.set_font("Arial", "B", 9)
        pdf.cell(26, 5, pdf_safe(f"{score:.1f}%"), align="R")


def pdf_tag_box(pdf, title, items, fill_color=(248, 250, 252),
                border_color=(226, 232, 240), accent=(37, 99, 235)):
    text = ", ".join(items) if items else "No data available."

    pdf.set_font("Arial", "", 8.7)
    line_count = pdf_wrap_count(pdf, text, 174)
    box_h = max(22, 13 + line_count * 5)

    pdf_ensure_space(pdf, box_h + 5, "Skills and Recommendation Analysis", "Continued")
    y = pdf.get_y()

    pdf.set_fill_color(*fill_color)
    pdf.set_draw_color(*border_color)
    pdf.rect(14, y, 182, box_h, "DF")

    pdf.set_fill_color(*accent)
    pdf.rect(14, y, 3, box_h, "F")

    pdf.set_xy(21, y + 4)
    pdf.set_font("Arial", "B", 9.5)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(169, 5, pdf_safe(title), ln=True)

    pdf.set_x(21)
    pdf.set_font("Arial", "", 8.7)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(169, 5, pdf_safe(text), align="L")
    pdf.set_y(y + box_h + 5)


def pdf_role_table(pdf, rows):
    col_widths = [98, 42, 42]
    row_h = 7.3

    def draw_header():
        pdf.set_font("Arial", "B", 8.4)
        pdf.set_fill_color(30, 64, 175)
        pdf.set_draw_color(191, 219, 254)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(col_widths[0], 8, "Recommended Role", border=1, align="L", fill=True)
        pdf.cell(col_widths[1], 8, "Match Score", border=1, align="C", fill=True)
        pdf.cell(col_widths[2], 8, "Priority", border=1, align="C", fill=True)
        pdf.ln()

    draw_header()
    pdf.set_font("Arial", "", 8.2)

    for index, (role, score) in enumerate(rows):
        if pdf.get_y() > 266:
            pdf_continue_page(pdf, "Role Recommendations", "Continued")
            draw_header()
            pdf.set_font("Arial", "", 8.2)

        if score >= 80:
            priority = "High"
            fill = (220, 252, 231)
        elif score >= 60:
            priority = "Medium"
            fill = (254, 243, 199)
        else:
            priority = "Low"
            fill = (254, 242, 242) if index % 2 == 0 else (255, 247, 247)

        pdf.set_fill_color(*fill)
        pdf.set_draw_color(203, 213, 225)
        pdf.set_text_color(31, 41, 55)
        pdf.cell(col_widths[0], row_h, pdf_safe(role), border=1, fill=True)
        pdf.cell(col_widths[1], row_h, pdf_safe(f"{score:.2f}%"), border=1, align="C", fill=True)
        pdf.cell(col_widths[2], row_h, pdf_safe(priority), border=1, align="C", fill=True)
        pdf.ln()


def pdf_candidate_table(pdf, bulk_results):
    widths = [64, 24, 28, 38, 28]

    def draw_header():
        pdf.set_font("Arial", "B", 7.5)
        pdf.set_fill_color(30, 64, 175)
        pdf.set_draw_color(191, 219, 254)
        pdf.set_text_color(255, 255, 255)
        headers = ["Candidate File", "Final ATS", "Complete", "Status", "Top Role"]

        for width, header in zip(widths, headers):
            pdf.cell(width, 8, header, border=1, align="C", fill=True)
        pdf.ln()

    draw_header()
    pdf.set_font("Arial", "", 7.2)

    for row in bulk_results:
        if pdf.get_y() > 266:
            pdf_continue_page(pdf, "Candidate Ranking Table", "Continued")
            draw_header()
            pdf.set_font("Arial", "", 7.2)

        score = float(row["ATS Score"])

        if score >= 80:
            fill = (220, 252, 231)
        elif score >= 60:
            fill = (254, 243, 199)
        else:
            fill = (254, 242, 242)

        file_name = clean_pdf_text(row["Candidate File"])
        if len(file_name) > 38:
            file_name = file_name[:38] + "..."

        role = clean_pdf_text(row["Top Role"])
        if len(role) > 18:
            role = role[:18] + "..."

        status = clean_pdf_text(row["Status"].replace("Candidate", "").strip())

        pdf.set_fill_color(*fill)
        pdf.set_draw_color(203, 213, 225)
        pdf.set_text_color(31, 41, 55)
        pdf.cell(widths[0], 8, file_name, border=1, fill=True)
        pdf.cell(widths[1], 8, pdf_safe(f"{score:.2f}%"), border=1, align="C", fill=True)
        pdf.cell(widths[2], 8, pdf_safe(f"{float(row['Resume Strength']):.1f}%"), border=1, align="C", fill=True)
        pdf.cell(widths[3], 8, status, border=1, align="C", fill=True)
        pdf.cell(widths[4], 8, role, border=1, align="C", fill=True)
        pdf.ln()


def pdf_bulk_score_breakdown(pdf, bulk_results):
    for index, row in enumerate(bulk_results, start=1):
        pdf_ensure_space(pdf, 29, "Bulk Candidate Score Breakdown", "Continued")
        y = pdf.get_y()

        score = float(row["ATS Score"])
        if score >= 80:
            accent = (22, 163, 74)
            fill = (240, 253, 244)
        elif score >= 60:
            accent = (217, 119, 6)
            fill = (255, 251, 235)
        else:
            accent = (220, 38, 38)
            fill = (254, 242, 242)

        pdf.set_fill_color(*fill)
        pdf.set_draw_color(226, 232, 240)
        pdf.rect(14, y, 182, 25, "DF")
        pdf.set_fill_color(*accent)
        pdf.rect(14, y, 3, 25, "F")

        pdf.set_xy(21, y + 3)
        pdf.set_font("Arial", "B", 9)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(126, 5, pdf_safe(f"#{index}  {row['Candidate File']}"))

        pdf.set_xy(150, y + 3)
        pdf.set_font("Arial", "B", 10)
        pdf.set_text_color(*accent)
        pdf.cell(40, 5, pdf_safe(f"{score:.2f}%"), align="R")

        details = (
            f"Weighted Skill {float(row['Weighted Skill Score']):.2f}%   |   "
            f"Semantic AI {float(row['Semantic AI Score']):.2f}%   |   "
            f"Completeness {float(row['Resume Strength']):.1f}%"
        )

        pdf.set_xy(21, y + 10)
        pdf.set_font("Arial", "", 8.1)
        pdf.set_text_color(71, 85, 105)
        pdf.cell(169, 4.5, pdf_safe(details))

        pdf.set_xy(21, y + 16)
        pdf.set_font("Arial", "B", 8.1)
        pdf.set_text_color(51, 65, 85)
        pdf.cell(169, 4.5, pdf_safe(f"{row['Status']}  |  Top Role: {row['Top Role']}"))
        pdf.set_y(y + 29)


def clean_pdf_text(text):
    """Normalize extracted text before it is written into the PDF."""
    value = pdf_safe(text)
    value = value.replace("\x00", " ")
    value = value.replace("\t", " ")
    value = value.replace("\r", "\n")
    value = value.replace("\u00ad", "")
    value = value.replace("\ufeff", "")
    value = re.sub(r"[ ]{2,}", " ", value)
    value = re.sub(r" *\n *", "\n", value)
    return value.strip()


PDF_MAJOR_HEADINGS = {
    "CAREER OBJECTIVE", "PROFESSIONAL SUMMARY", "SUMMARY", "PROFILE",
    "SKILLS", "TECHNICAL SKILLS", "EXPERIENCE", "WORK EXPERIENCE",
    "INTERNSHIP EXPERIENCE", "INTERNSHIPS", "PROJECTS", "EDUCATION",
    "CERTIFICATIONS", "CERTIFICATIONS & ONLINE COURSES", "ACHIEVEMENTS",
    "AWARDS", "VOLUNTEER EXPERIENCE", "PUBLICATIONS", "DECLARATION"
}

PDF_MINOR_HEADINGS = {
    "TECHNICAL", "INTERPERSONAL SKILLS", "SOFT SKILLS", "STRATEGIC SKILLS",
    "PROGRAMMING LANGUAGES", "TOOLS & FRAMEWORKS", "DATA ANALYTICS",
    "LANGUAGES", "UNDERGRADUATION", "INTERMEDIATE", "HIGH SCHOOL"
}


def is_pdf_heading(line):
    normalized = clean_pdf_text(line).strip(" :-")
    upper = normalized.upper()

    if upper in PDF_MAJOR_HEADINGS:
        return "major"

    if upper in PDF_MINOR_HEADINGS:
        return "minor"

    if (
        normalized
        and 3 <= len(normalized) <= 55
        and normalized == upper
        and re.search(r"[A-Z]", normalized)
        and not re.search(r"[@|]", normalized)
        and len(normalized.split()) <= 7
    ):
        return "minor"

    return None


def prepare_resume_blocks(resume_text):
    raw_text = pdf_safe(resume_text).replace("\r", "\n")
    raw_text = raw_text.replace("\u00ad", "")
    raw_lines = raw_text.split("\n")

    lines = []
    for raw_line in raw_lines:
        line = re.sub(r"\s+", " ", raw_line).strip()
        lines.append(line)

    non_empty = [line for line in lines if line]
    if not non_empty:
        return "Candidate", "", []

    name = non_empty[0]
    contact_lines = []
    start_index = 1

    for index in range(1, min(len(non_empty), 15)):
        line = non_empty[index]
        if is_pdf_heading(line):
            start_index = index
            break
        contact_lines.append(line)
        start_index = index + 1

    cleaned_contacts = []
    phone_parts = []

    for line in contact_lines:
        token = line.strip(" |")
        if not token or token.upper() in {"P", "P:", "PHONE"}:
            continue

        if re.fullmatch(r"\+?\d[\d ]*", token):
            phone_parts.append(token)
        else:
            cleaned_contacts.append(token)

    if phone_parts:
        cleaned_contacts.insert(
            min(1, len(cleaned_contacts)),
            " ".join(phone_parts)
        )

    contact = " | ".join(cleaned_contacts)
    contact = re.sub(r"(?:\s*\|\s*){2,}", " | ", contact)
    contact = re.sub(r"\s+", " ", contact).strip(" |")

    body_lines = non_empty[start_index:]
    blocks = []
    paragraph_parts = []

    def flush_paragraph():
        if paragraph_parts:
            paragraph = " ".join(paragraph_parts)
            paragraph = re.sub(r"\s+", " ", paragraph).strip()
            if paragraph:
                blocks.append(("paragraph", paragraph))
            paragraph_parts.clear()

    bullet_pattern = re.compile(r"^[\-*>]+\s*")

    for line in body_lines:
        heading_type = is_pdf_heading(line)

        if heading_type:
            flush_paragraph()
            blocks.append((heading_type, line.strip(" :-")))
            continue

        is_bullet = bool(bullet_pattern.match(line))
        cleaned_line = bullet_pattern.sub("", line).strip()

        if is_bullet:
            flush_paragraph()
            blocks.append(("bullet", cleaned_line))
            continue

        if (
            ":" in cleaned_line
            and len(cleaned_line) <= 150
            and not re.search(r"https?://|www\.", cleaned_line.lower())
        ):
            flush_paragraph()
            blocks.append(("labeled", cleaned_line))
            continue

        # A short title followed by later bullets is presented as a subheading.
        words = cleaned_line.split()

        if (
            len(cleaned_line) <= 65
            and 2 <= len(words) <= 9
            and cleaned_line[0].isupper()
            and ":" not in cleaned_line
            and not cleaned_line.endswith((".", ";", ","))
            and " | " not in cleaned_line
            and not re.search(r"@|https?://|www\.", cleaned_line.lower())
        ):
            flush_paragraph()
            blocks.append(("subheading", cleaned_line))
            continue

        paragraph_parts.append(cleaned_line)

    flush_paragraph()
    return name, contact, blocks


def pdf_resume_major_heading(pdf, title):
    pdf_ensure_space(pdf, 14, "Resume Evidence", "Continued")
    y = pdf.get_y() + 1
    pdf.set_fill_color(239, 246, 255)
    pdf.set_draw_color(191, 219, 254)
    pdf.rect(14, y, 182, 10, "DF")
    pdf.set_fill_color(37, 99, 235)
    pdf.rect(14, y, 3, 10, "F")
    pdf.set_xy(21, y + 2.4)
    pdf.set_font("Arial", "B", 10)
    pdf.set_text_color(30, 64, 175)
    pdf.cell(169, 5, pdf_safe(title))
    pdf.set_y(y + 13)


def pdf_resume_minor_heading(pdf, title):
    pdf_ensure_space(pdf, 10, "Resume Evidence", "Continued")
    pdf.ln(1)
    pdf.set_x(17)
    pdf.set_font("Arial", "B", 8.8)
    pdf.set_text_color(71, 85, 105)
    pdf.cell(176, 5, pdf_safe(title))
    pdf.ln(6)


def pdf_resume_bullet(pdf, text):
    pdf.set_font("Arial", "", 8.25)
    line_count = pdf_wrap_count(pdf, text, 168)
    pdf_ensure_space(pdf, line_count * 4.8 + 4, "Resume Evidence", "Continued")
    y = pdf.get_y() + 0.6
    pdf.set_fill_color(59, 130, 246)
    pdf.rect(18, y + 1.5, 1.8, 1.8, "F")
    pdf.set_xy(23, y)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(168, 4.8, clean_pdf_text(text), align="L")
    pdf.ln(0.5)


def pdf_resume_paragraph(pdf, text):
    pdf.set_font("Arial", "", 8.25)
    line_count = pdf_wrap_count(pdf, text, 176)
    pdf_ensure_space(pdf, line_count * 4.8 + 4, "Resume Evidence", "Continued")
    pdf.set_x(17)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(176, 4.8, clean_pdf_text(text), align="L")
    pdf.ln(1.5)



def pdf_resume_labeled(pdf, text):
    label, value = text.split(":", 1)
    label = clean_pdf_text(label)
    value = clean_pdf_text(value)

    pdf.set_font("Arial", "", 8.25)
    line_count = pdf_wrap_count(pdf, f"{label}: {value}", 176)
    pdf_ensure_space(pdf, line_count * 4.8 + 4, "Resume Evidence", "Continued")

    pdf.set_x(17)
    pdf.set_font("Arial", "B", 8.25)
    pdf.set_text_color(15, 23, 42)
    label_width = min(55, pdf.get_string_width(label + ":") + 2)
    pdf.cell(label_width, 4.8, pdf_safe(label + ":"))

    pdf.set_font("Arial", "", 8.25)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(176 - label_width, 4.8, value, align="L")
    pdf.ln(0.8)

def pdf_resume_document(pdf, resume_text):
    name, contact, blocks = prepare_resume_blocks(resume_text)

    # Candidate identity card.
    pdf.set_fill_color(15, 23, 42)
    pdf.set_draw_color(15, 23, 42)
    y = pdf.get_y()
    pdf.rect(14, y, 182, 25, "DF")

    pdf.set_xy(19, y + 4)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(172, 6, pdf_safe(name))

    if contact:
        pdf.set_xy(19, y + 12)
        pdf.set_font("Arial", "", 7.8)
        pdf.set_text_color(191, 219, 254)
        pdf.multi_cell(172, 4.5, clean_pdf_text(contact), align="L")

    pdf.set_y(y + 30)

    for block_type, content in blocks:
        if block_type == "major":
            pdf_resume_major_heading(pdf, content)
        elif block_type == "minor":
            pdf_resume_minor_heading(pdf, content)
        elif block_type == "subheading":
            pdf_ensure_space(pdf, 9, "Resume Evidence", "Continued")
            pdf.set_x(17)
            pdf.set_font("Arial", "B", 8.7)
            pdf.set_text_color(15, 23, 42)
            pdf.cell(176, 5, pdf_safe(content))
            pdf.ln(6)
        elif block_type == "bullet":
            pdf_resume_bullet(pdf, content)
        elif block_type == "labeled":
            pdf_resume_labeled(pdf, content)
        else:
            pdf_resume_paragraph(pdf, content)


def create_single_pdf_report(
    user_type,
    requirement_type,
    selected_domain,
    uploaded_file_name,
    final_ats_score,
    ats_score,
    semantic_score,
    resume_strength_score,
    candidate_status,
    found_sections,
    missing_sections,
    found_skills,
    required_skills,
    matched_skills,
    missing_skills,
    top_3_jobs,
    sorted_jobs,
    improvement_suggestions,
    resume_text,
    job_description
):
    temp_files = []

    pie_fig = create_pie_chart(len(matched_skills), len(missing_skills), dark=False)
    pie_path = save_chart_to_temp(pie_fig)
    temp_files.append(pie_path)

    job_names = [job for job, score in sorted_jobs]
    job_scores = [score for job, score in sorted_jobs]
    job_fig = create_job_chart(
        job_names,
        job_scores,
        dark=True,
        max_roles=min(13, len(sorted_jobs))
    )
    job_path = save_chart_to_temp(job_fig)
    temp_files.append(job_path)

    pdf = PremiumPDF()

    # PAGE 1 - Executive summary.
    pdf.add_page()
    pdf_add_header(
        pdf,
        "ResumeIQ ATS Intelligence Report",
        "Explainable resume screening, skill-gap analysis and role recommendations"
    )

    pdf_metric_cards(
        pdf,
        [
            ("Final ATS", f"{final_ats_score:.2f}%"),
            ("Weighted Skill", f"{ats_score:.2f}%"),
            ("Semantic AI", f"{semantic_score:.2f}%"),
            ("Completeness", f"{resume_strength_score:.2f}%")
        ]
    )

    pdf_section_title(pdf, "Candidate Overview")
    pdf_candidate_summary(
        pdf,
        uploaded_file_name,
        user_type,
        selected_domain,
        requirement_type,
        len(found_skills),
        len(missing_skills)
    )
    pdf_status_banner(pdf, candidate_status, final_ats_score)

    pdf_section_title(pdf, "Skill Evidence and Top Role Matches")
    analysis_y = pdf.get_y()
    pdf.image(pie_path, x=18, y=analysis_y + 1, w=68)
    pdf_top_role_cards(pdf, top_3_jobs, 99, analysis_y + 2, width=97)
    pdf.set_y(analysis_y + 66)

    # PAGE 2 - Skills.
    pdf.add_page()
    pdf_add_header(
        pdf,
        "Skills and Requirement Analysis",
        "A clear comparison between resume evidence and the selected target"
    )

    pdf_tag_box(pdf, "Required Skills", required_skills,
                (239, 246, 255), (191, 219, 254), (37, 99, 235))
    pdf_tag_box(pdf, "Extracted Resume Skills", found_skills,
                (245, 243, 255), (221, 214, 254), (124, 58, 237))
    pdf_tag_box(pdf, "Matched Skills", matched_skills,
                (240, 253, 244), (187, 247, 208), (22, 163, 74))
    pdf_tag_box(pdf, "Missing Skills", missing_skills,
                (254, 242, 242), (254, 202, 202), (220, 38, 38))

    # PAGE 3 - Dashboard-matched job recommendation intelligence.
    pdf.add_page()
    pdf_add_header(
        pdf,
        "Job Recommendation Intelligence",
        "The same ranked role visualization used in the interactive dashboard"
    )

    # Keep the top-three role summary visible before the complete chart.
    pdf_top_role_cards(
        pdf,
        top_3_jobs,
        start_x=18,
        start_y=43,
        width=174
    )

    pdf.set_y(104)
    pdf_section_title(
        pdf,
        "Recommended Role Match Scores",
        accent=(124, 58, 237)
    )

    # The dark chart mirrors the dashboard: rank badges, priorities,
    # multicolour rounded bars, exact scores, and 60%/80% markers.
    chart_role_count = max(1, min(13, len(sorted_jobs)))
    chart_figure_height = max(6.2, 0.46 * chart_role_count + 2.6)
    chart_height_mm = 174 * chart_figure_height / 11.4
    chart_y = 119

    pdf.image(job_path, x=18, y=chart_y, w=174)
    pdf.set_y(min(267, chart_y + chart_height_mm + 3))
    pdf.set_font("Arial", "", 7.7)
    pdf.set_text_color(71, 85, 105)
    pdf.multi_cell(
        174,
        4.2,
        pdf_safe(
            "This PDF chart is the static version of the interactive dashboard. "
            "Hover tooltips are not available inside PDF files, but the ranking, "
            "colours, priorities, scores and threshold markers are preserved."
        ),
        align="L"
    )

    # PAGE 4 - Quality and action plan.
    pdf.add_page()
    pdf_add_header(
        pdf,
        "Resume Quality and Improvement Plan",
        "Actionable next steps to improve role alignment and ATS readiness"
    )

    pdf_section_title(pdf, "Resume Quality Check", accent=(5, 150, 105))
    pdf_bullet_list(
        pdf,
        [
            f"Found Sections: {', '.join(found_sections) if found_sections else 'None'}",
            f"Missing Sections: {', '.join(missing_sections) if missing_sections else 'No important sections missing'}"
        ]
    )

    pdf_section_title(pdf, "Priority Improvement Suggestions", accent=(234, 88, 12))
    pdf_bullet_list(pdf, improvement_suggestions, "No major improvements needed.")

    pdf_section_title(pdf, "All Job Recommendations", accent=(124, 58, 237))
    pdf_role_table(pdf, sorted_jobs)

    # Optional JD page.
    if job_description and clean_pdf_text(job_description):
        pdf.add_page()
        pdf_add_header(
            pdf,
            "Target Job Description",
            "Requirement evidence used for semantic matching"
        )
        pdf_section_title(pdf, "Job Description", accent=(8, 145, 178))
        pdf_paragraph(pdf, job_description, font_size=8.6, line_height=5.1)

    # Formatted resume evidence pages.
    pdf.add_page()
    pdf_add_header(
        pdf,
        "Formatted Resume Evidence",
        "Cleaned and structured text extracted from the uploaded resume"
    )
    pdf_resume_document(pdf, resume_text)

    raw_output = pdf.output(dest="S")
    pdf_output = (
        raw_output.encode("latin-1")
        if isinstance(raw_output, str)
        else bytes(raw_output)
    )

    for path in temp_files:
        try:
            os.remove(path)
        except OSError:
            pass

    return pdf_output


def create_bulk_pdf_report(bulk_results, required_skills):
    temp_files = []

    bulk_fig = create_bulk_chart(bulk_results, dark=True)
    bulk_chart_path = save_chart_to_temp(bulk_fig)
    temp_files.append(bulk_chart_path)

    pdf = PremiumPDF()

    pdf.add_page()
    pdf_add_header(
        pdf,
        "ResumeIQ Bulk Screening Report",
        "Professional HR candidate ranking and explainable score summary"
    )

    total_candidates = len(bulk_results)
    highly_suitable = len([r for r in bulk_results if r["Status"] == "Highly Suitable Candidate"])
    suitable = len([r for r in bulk_results if r["Status"] == "Suitable Candidate"])
    not_suitable = len([r for r in bulk_results if r["Status"] == "Not Suitable Candidate"])

    pdf_metric_cards(
        pdf,
        [
            ("Total Candidates", str(total_candidates)),
            ("Highly Suitable", str(highly_suitable)),
            ("Suitable", str(suitable)),
            ("Needs Improvement", str(not_suitable))
        ]
    )

    pdf_tag_box(pdf, "Active Required Skills", required_skills,
                (239, 246, 255), (191, 219, 254), (37, 99, 235))

    pdf_section_title(
        pdf,
        "Dashboard-Matched Candidate Intelligence",
        accent=(8, 145, 178)
    )
    pdf.image(bulk_chart_path, x=14, w=182)

    pdf.add_page()
    pdf_add_header(
        pdf,
        "Candidate Ranking Table",
        "Candidates sorted from highest to lowest Final ATS score"
    )
    pdf_candidate_table(pdf, bulk_results)

    pdf.add_page()
    pdf_add_header(
        pdf,
        "Candidate Score Breakdown",
        "Final ATS, weighted skill, semantic AI and section completeness"
    )
    pdf_bulk_score_breakdown(pdf, bulk_results)

    raw_output = pdf.output(dest="S")
    pdf_output = (
        raw_output.encode("latin-1")
        if isinstance(raw_output, str)
        else bytes(raw_output)
    )

    for path in temp_files:
        try:
            os.remove(path)
        except OSError:
            pass

    return pdf_output


# ============================================================
# INTERACTIVE UI HELPERS
# ============================================================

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



# ============================================================
# CONTROLLED ANALYSIS HELPERS
# ============================================================

def uploaded_file_signature(uploaded_file):
    if uploaded_file is None:
        return "no-file"

    try:
        file_bytes = uploaded_file.getvalue()
    except Exception:
        file_bytes = b""

    digest = hashlib.sha256(file_bytes).hexdigest()[:20]

    return (
        f"{uploaded_file.name}|"
        f"{getattr(uploaded_file, 'size', len(file_bytes))}|"
        f"{digest}"
    )


def uploaded_files_signature(uploaded_files):
    if not uploaded_files:
        return "no-files"

    return "||".join(
        uploaded_file_signature(uploaded_file)
        for uploaded_file in uploaded_files
    )


def analysis_target_signature(
    user_type,
    requirement_type,
    selected_domain,
    required_skills,
    job_description
):
    target_text = "|".join(
        [
            str(user_type or ""),
            str(requirement_type or ""),
            str(selected_domain or ""),
            ",".join(required_skills or []),
            str(job_description or "")
        ]
    )

    return hashlib.sha256(
        target_text.encode("utf-8", errors="ignore")
    ).hexdigest()[:20]


def render_analysis_action_card(title, copy, badge_text):
    render_html(
        f'''
        <div class="analysis-action-shell">
            <div>
                <div class="analysis-action-title">{safe_html(title)}</div>
                <div class="analysis-action-copy">{safe_html(copy)}</div>
            </div>
            <div class="analysis-action-badge">{safe_html(badge_text)}</div>
        </div>
        '''
    )


def render_bulk_interactive_chart(
    bulk_results,
    metric_key="ATS Score",
    metric_label="Final ATS"
):
    if not bulk_results:
        st.info("No candidate results are available for comparison.")
        return

    palette = [
        "#a855f7",
        "#22c55e",
        "#38bdf8",
        "#f59e0b",
        "#fb7185",
        "#14b8a6",
        "#818cf8",
        "#f97316",
        "#94a3b8",
        "#ec4899",
        "#eab308",
        "#06b6d4",
        "#8b5cf6",
        "#10b981"
    ]

    chart_rows = sorted(
        bulk_results,
        key=lambda row: float(row.get(metric_key, 0.0)),
        reverse=True
    )

    rows_html = []

    for index, result in enumerate(chart_rows, start=1):
        score = max(
            0.0,
            min(100.0, float(result.get(metric_key, 0.0)))
        )
        color = palette[(index - 1) % len(palette)]
        candidate_name = safe_html(result.get("Candidate File", "Candidate"))
        short_name = safe_html(
            short_candidate_name(
                result.get("Candidate File", "Candidate"),
                limit=31
            )
        )
        status = str(result.get("Status", "Not Available"))
        top_role = safe_html(result.get("Top Role", "N/A"))

        if status == "Highly Suitable Candidate":
            status_class = "bulk-status-high"
        elif status == "Suitable Candidate":
            status_class = "bulk-status-mid"
        else:
            status_class = "bulk-status-low"

        tooltip = safe_html(
            f"Rank {index} | {result.get('Candidate File', 'Candidate')} | "
            f"{metric_label}: {score:.2f}% | {status} | "
            f"Top Role: {result.get('Top Role', 'N/A')}"
        )

        rows_html.append(
            f'<div class="bulk-chart-row" title="{tooltip}">'
            f'<div class="bulk-candidate-wrap">'
            f'<div class="bulk-rank-badge">{index:02d}</div>'
            f'<div style="min-width:0;">'
            f'<div class="bulk-candidate-name" title="{candidate_name}">{short_name}</div>'
            f'<div class="bulk-candidate-meta">'
            f'<span class="{status_class}">{safe_html(status)}</span>'
            f'<span>•</span><span>{top_role}</span>'
            f'</div></div></div>'
            f'<div class="bulk-bar-track">'
            f'<span class="bulk-threshold bulk-threshold-60"></span>'
            f'<span class="bulk-threshold bulk-threshold-80"></span>'
            f'<div class="bulk-bar-fill" style="width:{score:.2f}%;--candidate-color:{color};"></div>'
            f'</div>'
            f'<div class="bulk-score-box">{score:.1f}%<small>{safe_html(metric_label)}</small></div>'
            f'</div>'
        )

    chart_html = (
        '<div class="bulk-intelligence-shell">'
        '<div class="bulk-intelligence-header">'
        '<div>'
        '<div class="bulk-intelligence-eyebrow">Interactive Candidate Intelligence</div>'
        f'<div class="bulk-intelligence-title">{safe_html(metric_label)} Comparison</div>'
        '<div class="bulk-intelligence-copy">Hover over a candidate to view the complete file name, score, status, and strongest role.</div>'
        '</div>'
        f'<div class="bulk-intelligence-badge">{len(chart_rows)} candidates compared</div>'
        '</div>'
        '<div class="bulk-chart-legend">'
        '<div class="bulk-legend-item"><span class="bulk-legend-dot" style="background:#22c55e;"></span>80% and above</div>'
        '<div class="bulk-legend-item"><span class="bulk-legend-dot" style="background:#f59e0b;"></span>60% to 79.99%</div>'
        '<div class="bulk-legend-item"><span class="bulk-legend-dot" style="background:#ef4444;"></span>Below 60%</div>'
        '<div class="bulk-legend-item">Each candidate uses a separate bar color</div>'
        '</div>'
        '<div class="bulk-chart-scale">'
        '<div>Candidate</div>'
        '<div class="bulk-scale-values"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span><span>100</span></div>'
        '<div style="text-align:right;">Score</div>'
        '</div>'
        '<div class="bulk-chart-scroll">'
        + ''.join(rows_html)
        + '</div>'
        '<div class="bulk-chart-note">'
        '<div class="bulk-chart-note-icon">💡</div>'
        '<div>The gold dashed marker represents 60%. The green dashed marker represents 80%. Use the score selector above to compare Final ATS, weighted skill, Semantic AI, or completeness.</div>'
        '</div>'
        '</div>'
    )

    render_html(chart_html)


# ============================================================
# SIDEBAR CONTROLS
# ============================================================

with st.sidebar:
    render_html(
        """
        <div class="sidebar-brand-next">
            <div class="sidebar-logo-row">
                <div class="sidebar-logo-mark">🎯</div>
                <div class="sidebar-brand-next-title">ResumeIQ</div>
            </div>
            <div class="sidebar-brand-next-copy">
                An explainable AI workspace for resume analysis, career guidance,
                and candidate screening.
            </div>
            <div class="sidebar-workflow">
                <div class="sidebar-flow-item">
                    <div class="sidebar-flow-dot">1</div>
                    <div>
                        <div class="sidebar-flow-title">Configure target</div>
                        <div class="sidebar-flow-copy">Choose your role or HR requirement.</div>
                    </div>
                </div>
                <div class="sidebar-flow-item">
                    <div class="sidebar-flow-dot">2</div>
                    <div>
                        <div class="sidebar-flow-title">Analyze evidence</div>
                        <div class="sidebar-flow-copy">Skills, context, quality, and role fit.</div>
                    </div>
                </div>
                <div class="sidebar-flow-item">
                    <div class="sidebar-flow-dot">3</div>
                    <div>
                        <div class="sidebar-flow-title">Export decision</div>
                        <div class="sidebar-flow-copy">CSV and polished PDF intelligence.</div>
                    </div>
                </div>
            </div>
        </div>
        """
    )

    st.markdown('<div class="sidebar-kicker">Workspace</div>', unsafe_allow_html=True)

    user_type = st.radio(
        "Choose workspace",
        ["Student", "HR"],
        horizontal=True,
        label_visibility="collapsed"
    )

    selected_domain = None
    required_skills = []
    job_description = ""
    requirement_type = "Job Domain"

    if user_type == "Student":
        st.markdown('<div class="sidebar-kicker">Student Setup</div>', unsafe_allow_html=True)

        selected_domain = st.selectbox(
            "Target Job Domain",
            list(job_domains.keys())
        )

        required_skills = job_domains[selected_domain]
        resume_mode = "Single Resume"

        st.markdown(
            f"""
            <div class="sidebar-summary">
                <div class="sidebar-summary-title">Current Target</div>
                <div class="sidebar-summary-value">{safe_html(selected_domain)}</div>
                <div class="sidebar-summary-copy">
                    {len(required_skills)} required skills will be checked.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown('<div class="sidebar-kicker">HR Screening Setup</div>', unsafe_allow_html=True)

        resume_mode = st.radio(
            "Screening Mode",
            ["Single Resume", "Multiple Resumes"],
            horizontal=True
        )

        requirement_type = st.radio(
            "Requirement Source",
            ["Job Domain", "Required Skills", "Custom Skills", "Job Description"]
        )

        if requirement_type == "Job Domain":
            selected_domain = st.selectbox(
                "Select Job Domain",
                list(job_domains.keys())
            )
            required_skills = job_domains[selected_domain]

        elif requirement_type == "Required Skills":
            required_skills = st.multiselect(
                "Choose Required Skills",
                skills_list
            )

        elif requirement_type == "Custom Skills":
            custom_skills = st.text_area(
                "Enter Skills",
                placeholder="Python, SQL, Machine Learning, Power BI",
                height=120
            )

            required_skills = [
                skill.strip()
                for skill in custom_skills.split(",")
                if skill.strip()
            ]

        else:
            job_description = st.text_area(
                "Paste Job Description",
                height=190,
                placeholder="Paste the complete job description here..."
            )

            required_skills = extract_skills_from_text(
                job_description,
                skills_list
            )

            if job_description:
                if required_skills:
                    st.success(f"{len(required_skills)} skills detected from the job description.")
                else:
                    st.warning("No known skills were detected from the job description.")

        target_name = selected_domain or requirement_type

        st.markdown(
            f"""
            <div class="sidebar-summary">
                <div class="sidebar-summary-title">Active Requirement</div>
                <div class="sidebar-summary-value">{safe_html(target_name)}</div>
                <div class="sidebar-summary-copy">
                    {len(required_skills)} required skills currently selected.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div class="formula-mini">
            <div class="sidebar-summary-title">How Final ATS is calculated</div>
            <div class="sidebar-summary-value">70% Skill + 30% Semantic AI</div>
            <div class="sidebar-summary-copy">
                A transparent scoring method that balances exact skill evidence
                with contextual similarity.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# MULTIPLE RESUME HR DASHBOARD
# ============================================================

if user_type == "HR" and resume_mode == "Multiple Resumes":

    render_section_header(
        "🏢",
        "Interactive HR Talent Intelligence",
        "Launch bulk candidate screening",
        "Configure the requirement, select a candidate batch, and click Analyze Selected Resumes."
    )

    render_analysis_launchpad(
        target_label=selected_domain or requirement_type,
        required_skills=required_skills,
        user_type=user_type
    )

    render_html(
        '''
        <div class="upload-zone-title">
            <div class="upload-zone-heading">📂 Upload Candidate Resume Batch</div>
            <div class="upload-zone-note">Multiple PDFs • Analyze on command</div>
        </div>
        '''
    )

    uploaded_files = st.file_uploader(
        "Upload candidate resume PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        help="Upload multiple readable PDF resumes for ranking.",
        label_visibility="collapsed",
        key="bulk_resume_uploader"
    )

    render_html(
        '''
        <div class="upload-trust-row">
            <div class="upload-trust-item">
                <strong>🧠 Consistent AI scoring</strong>
                Every candidate is measured against the same selected requirement.
            </div>
            <div class="upload-trust-item">
                <strong>🎛️ Controlled ranking</strong>
                Results appear only after you click Analyze Selected Resumes.
            </div>
            <div class="upload-trust-item">
                <strong>📊 HR-ready reports</strong>
                Export ranking details, charts, score breakdowns, and candidate evidence.
            </div>
        </div>
        '''
    )

    bulk_file_signature = uploaded_files_signature(uploaded_files)
    bulk_target_signature = analysis_target_signature(
        user_type,
        requirement_type,
        selected_domain,
        required_skills,
        job_description
    )
    bulk_context_signature = hashlib.sha256(
        f"{bulk_file_signature}|{bulk_target_signature}".encode("utf-8")
    ).hexdigest()

    if st.session_state.get("bulk_context_signature") != bulk_context_signature:
        st.session_state["bulk_context_signature"] = bulk_context_signature
        st.session_state.pop("bulk_analysis_results", None)

    if uploaded_files:
        render_analysis_action_card(
            "Candidate batch is ready for analysis",
            (
                f"{len(uploaded_files)} PDF resumes are selected. Results will not be generated "
                "until you click the button below."
            ),
            f"{len(uploaded_files)} files ready"
        )

        if len(required_skills) == 0:
            st.warning(
                "Please select required skills, enter custom skills, or provide a job description."
            )

        bulk_button_label = (
            "🔄 Re-analyze Selected Resumes"
            if st.session_state.get("bulk_analysis_results")
            else f"🚀 Analyze {len(uploaded_files)} Selected Resumes"
        )

        analyze_bulk_clicked = st.button(
            bulk_button_label,
            type="primary",
            width="stretch",
            disabled=(len(required_skills) == 0),
            key="analyze_bulk_resumes_button"
        )

        if analyze_bulk_clicked:
            bulk_results = []
            progress = st.progress(0, text="Preparing candidate analysis...")

            try:
                for index, resume_file in enumerate(uploaded_files, start=1):
                    progress.progress(
                        index / len(uploaded_files),
                        text=(
                            f"Analyzing {resume_file.name} "
                            f"({index}/{len(uploaded_files)})"
                        )
                    )

                    result = analyze_resume_file(
                        resume_file,
                        required_skills,
                        selected_domain,
                        job_description
                    )

                    bulk_results.append({
                        "Candidate File": resume_file.name,
                        "Candidate": short_candidate_name(resume_file.name),
                        "ATS Score": round(result["final_ats_score"], 2),
                        "Weighted Skill Score": round(result["ats_score"], 2),
                        "Semantic AI Score": round(result["semantic_score"], 2),
                        "Resume Strength": round(result["resume_strength_score"], 2),
                        "Status": result["candidate_status"],
                        "Matched Skills": (
                            ", ".join(result["matched_skills"])
                            if result["matched_skills"]
                            else "No matched skills"
                        ),
                        "Missing Skills": (
                            ", ".join(result["missing_skills"])
                            if result["missing_skills"]
                            else "No missing skills"
                        ),
                        "Top Role": result["top_role"],
                        "Top Role Match": f"{result['top_role_score']}%",
                        "Found Sections": ", ".join(result["found_sections"]),
                        "Missing Sections": (
                            ", ".join(result["missing_sections"])
                            if result["missing_sections"]
                            else "No important sections missing"
                        )
                    })

                bulk_results = sorted(
                    bulk_results,
                    key=lambda row: row["ATS Score"],
                    reverse=True
                )
                st.session_state["bulk_analysis_results"] = bulk_results

            except Exception as error:
                st.error(f"Candidate analysis could not be completed: {error}")
                st.session_state.pop("bulk_analysis_results", None)

            finally:
                progress.empty()

        bulk_results = st.session_state.get("bulk_analysis_results")

        if bulk_results:
            render_html(
                '<div class="analysis-result-note">✅ Analysis completed. '
                'The results remain visible until the selected resumes or requirement changes.</div>'
            )

            render_html(
                f'''
                <div class="file-summary">
                    <div>
                        <div class="file-name">Candidate batch analyzed successfully</div>
                        <div class="file-meta">
                            {len(bulk_results)} resumes compared using {len(required_skills)} required skills.
                        </div>
                    </div>
                    <div class="target-pill">{safe_html(selected_domain or requirement_type)}</div>
                </div>
                '''
            )

            total_candidates = len(bulk_results)
            highly_suitable_count = len([
                row for row in bulk_results
                if row["Status"] == "Highly Suitable Candidate"
            ])
            suitable_count = len([
                row for row in bulk_results
                if row["Status"] == "Suitable Candidate"
            ])
            not_suitable_count = len([
                row for row in bulk_results
                if row["Status"] == "Not Suitable Candidate"
            ])

            metric1, metric2, metric3, metric4 = st.columns(4)
            metric1.metric("Total Candidates", total_candidates)
            metric2.metric("Highly Suitable", highly_suitable_count)
            metric3.metric("Suitable", suitable_count)
            metric4.metric("Needs Improvement", not_suitable_count)

            tab1, tab2, tab3 = st.tabs(
                ["🏆 Candidate Ranking", "📊 Visual Comparison", "📥 Export Center"]
            )

            with tab1:
                render_tab_banner(
                    "🏆",
                    "Candidate Ranking",
                    "Review the strongest candidates using Final ATS and AI score components.",
                    "purple"
                )

                best_candidate = bulk_results[0]

                render_html(
                    f'''
                    <div class="status-panel status-high" style="min-height:auto; margin-bottom:16px;">
                        <div class="status-kicker">Top Ranked Candidate</div>
                        <div class="status-title">🥇 {safe_html(best_candidate['Candidate File'])}</div>
                        <div class="status-copy">
                            Final ATS: <strong>{best_candidate['ATS Score']:.2f}%</strong> &nbsp;•&nbsp;
                            Status: <strong>{safe_html(best_candidate['Status'])}</strong> &nbsp;•&nbsp;
                            Best Role: <strong>{safe_html(best_candidate['Top Role'])}</strong>
                        </div>
                    </div>
                    '''
                )

                ranking_df = pd.DataFrame(bulk_results)
                clean_table = ranking_df[
                    [
                        "Candidate",
                        "ATS Score",
                        "Weighted Skill Score",
                        "Semantic AI Score",
                        "Resume Strength",
                        "Status",
                        "Top Role"
                    ]
                ].rename(
                    columns={
                        "ATS Score": "Final ATS",
                        "Resume Strength": "Completeness"
                    }
                )

                st.dataframe(
                    clean_table,
                    width="stretch",
                    hide_index=True
                )

                with st.expander("View complete candidate details"):
                    full_table = ranking_df[
                        [
                            "Candidate File",
                            "ATS Score",
                            "Weighted Skill Score",
                            "Semantic AI Score",
                            "Resume Strength",
                            "Status",
                            "Matched Skills",
                            "Missing Skills",
                            "Top Role",
                            "Top Role Match",
                            "Found Sections",
                            "Missing Sections"
                        ]
                    ]
                    st.dataframe(
                        full_table,
                        width="stretch",
                        hide_index=True
                    )

            with tab2:
                render_tab_banner(
                    "📊",
                    "Interactive Visual Comparison",
                    "Switch between score components and hover over candidates for detailed information.",
                    "cyan"
                )

                metric_options = {
                    "Final ATS": "ATS Score",
                    "Weighted Skill": "Weighted Skill Score",
                    "Semantic AI": "Semantic AI Score",
                    "Completeness": "Resume Strength"
                }

                selected_metric_label = st.radio(
                    "Score component",
                    list(metric_options.keys()),
                    horizontal=True,
                    key="bulk_visual_metric"
                )
                selected_metric_key = metric_options[selected_metric_label]

                selected_scores = [
                    float(row.get(selected_metric_key, 0.0))
                    for row in bulk_results
                ]

                visual1, visual2, visual3 = st.columns(3)
                visual1.metric(
                    f"Highest {selected_metric_label}",
                    f"{max(selected_scores):.2f}%"
                )
                visual2.metric(
                    f"Average {selected_metric_label}",
                    f"{sum(selected_scores) / len(selected_scores):.2f}%"
                )
                visual3.metric(
                    "Highest-to-Lowest Gap",
                    f"{max(selected_scores) - min(selected_scores):.2f}%"
                )

                render_bulk_interactive_chart(
                    bulk_results,
                    metric_key=selected_metric_key,
                    metric_label=selected_metric_label
                )

                mapping_rows = []
                for index, result in enumerate(bulk_results, start=1):
                    mapping_rows.append({
                        "Rank": index,
                        "Candidate": result["Candidate File"],
                        "Final ATS": f"{result['ATS Score']}%",
                        "Weighted Skill": f"{result['Weighted Skill Score']}%",
                        "Semantic AI": f"{result['Semantic AI Score']}%",
                        "Completeness": f"{result['Resume Strength']}%",
                        "Status": result["Status"],
                        "Top Role": result["Top Role"]
                    })

                with st.expander("View candidate reference table"):
                    st.dataframe(
                        pd.DataFrame(mapping_rows),
                        width="stretch",
                        hide_index=True
                    )

            with tab3:
                render_tab_banner(
                    "📥",
                    "HR Export Center",
                    "Download spreadsheet-ready results or a polished premium PDF.",
                    "green"
                )

                export_left, export_right = st.columns(2)
                bulk_csv = create_bulk_csv_report(bulk_results)
                bulk_pdf = create_bulk_pdf_report(
                    bulk_results,
                    required_skills
                )

                with export_left:
                    render_html(
                        '''
                        <div class="report-card report-bulk-csv">
                            <div class="report-icon">📊</div>
                            <div class="report-title">Candidate Ranking CSV</div>
                            <div class="report-copy">
                                Spreadsheet-ready Final ATS, weighted skill,
                                Semantic AI, completeness, and ranking details.
                            </div>
                        </div>
                        '''
                    )
                    st.download_button(
                        label="Download Bulk CSV",
                        data=bulk_csv,
                        file_name="Bulk_Candidate_Ranking_Report.csv",
                        mime="text/csv"
                    )

                with export_right:
                    render_html(
                        '''
                        <div class="report-card report-bulk-pdf">
                            <div class="report-icon">📄</div>
                            <div class="report-title">Premium HR PDF</div>
                            <div class="report-copy">
                                Presentation-ready summary metrics, candidate ranking,
                                charts, and detailed score breakdowns.
                            </div>
                        </div>
                        '''
                    )
                    st.download_button(
                        label="Download Premium Bulk PDF",
                        data=bulk_pdf,
                        file_name="Premium_Bulk_Candidate_Ranking_Report.pdf",
                        mime="application/pdf"
                    )

    else:
        render_empty_state(is_bulk=True)


# ============================================================
# SINGLE RESUME DASHBOARD
# ============================================================

else:

    target_label = selected_domain if selected_domain else requirement_type

    render_section_header(
        "✨",
        "Interactive Resume Intelligence",
        "Launch a complete ATS analysis",
        f"Target selected: {target_label}. Upload a resume, then click Analyze Resume."
    )

    render_analysis_launchpad(
        target_label=target_label,
        required_skills=required_skills,
        user_type=user_type
    )

    render_html(
        '''
        <div class="upload-zone-title">
            <div class="upload-zone-heading">📤 Upload Resume PDF</div>
            <div class="upload-zone-note">Secure • Controlled • Explainable</div>
        </div>
        '''
    )

    uploaded_file = st.file_uploader(
        "Upload a resume PDF",
        type=["pdf"],
        help="Use a readable, text-based PDF for the best result.",
        label_visibility="collapsed",
        key="single_resume_uploader"
    )

    render_html(
        '''
        <div class="upload-trust-row">
            <div class="upload-trust-item">
                <strong>🔒 Local analysis flow</strong>
                The uploaded file is processed only for the current analysis session.
            </div>
            <div class="upload-trust-item">
                <strong>🎛️ Analyze when ready</strong>
                Results appear only after you click the Analyze Resume button.
            </div>
            <div class="upload-trust-item">
                <strong>📥 Export-ready output</strong>
                Download complete ATS intelligence as CSV and a polished PDF.
            </div>
        </div>
        '''
    )

    single_file_signature = uploaded_file_signature(uploaded_file)
    single_target_signature = analysis_target_signature(
        user_type,
        requirement_type,
        selected_domain,
        required_skills,
        job_description
    )
    single_context_signature = hashlib.sha256(
        f"{single_file_signature}|{single_target_signature}".encode("utf-8")
    ).hexdigest()

    if st.session_state.get("single_context_signature") != single_context_signature:
        st.session_state["single_context_signature"] = single_context_signature
        st.session_state.pop("single_analysis_result", None)

    if uploaded_file is not None:
        render_analysis_action_card(
            "Resume is ready for analysis",
            (
                f"{uploaded_file.name} has been selected. ATS scores and results "
                "will appear only after you click the button below."
            ),
            "1 PDF ready"
        )

        if len(required_skills) == 0:
            st.warning(
                "Please select required skills, enter custom skills, or provide a job description."
            )

        single_button_label = (
            "🔄 Re-analyze Resume"
            if st.session_state.get("single_analysis_result")
            else "🚀 Analyze Resume"
        )

        analyze_single_clicked = st.button(
            single_button_label,
            type="primary",
            width="stretch",
            disabled=(len(required_skills) == 0),
            key="analyze_single_resume_button"
        )

        if analyze_single_clicked:
            try:
                with st.spinner("Reading the resume and running AI analysis..."):
                    result = analyze_resume_file(
                        uploaded_file,
                        required_skills,
                        selected_domain,
                        job_description
                    )
                st.session_state["single_analysis_result"] = result
            except Exception as error:
                st.error(f"Resume analysis could not be completed: {error}")
                st.session_state.pop("single_analysis_result", None)

        result = st.session_state.get("single_analysis_result")

        if result:
            render_html(
                '<div class="analysis-result-note">✅ Analysis completed. '
                'The results remain visible until the resume or target requirement changes.</div>'
            )

            resume_text = result["resume_text"]
            found_skills = result["found_skills"]
            found_sections = result["found_sections"]
            missing_sections = result["missing_sections"]
            resume_strength_score = result["resume_strength_score"]
            matched_skills = result["matched_skills"]
            missing_skills = result["missing_skills"]
            ats_score = result["ats_score"]
            semantic_score = result["semantic_score"]
            final_ats_score = result["final_ats_score"]
            candidate_status = result["candidate_status"]
            sorted_jobs = result["sorted_jobs"]
            top_3_jobs = sorted_jobs[:3]

            improvement_suggestions = get_improvement_suggestions(
                missing_sections,
                missing_skills,
                found_skills,
                resume_text
            )

            render_html(
                f'''
                <div class="file-summary">
                    <div>
                        <div class="file-name">✅ {safe_html(uploaded_file.name)}</div>
                        <div class="file-meta">
                            Resume parsed successfully • {len(found_skills)} skills detected •
                            {len(found_sections)} sections found
                        </div>
                    </div>
                    <div class="target-pill">{safe_html(target_label)}</div>
                </div>
                '''
            )

            render_metric_grid(
                [
                    {
                        "label": "Final ATS Score",
                        "value": f"{final_ats_score:.2f}%",
                        "icon": "🎯",
                        "tone": "blue"
                    },
                    {
                        "label": "Weighted Skill Score",
                        "value": f"{ats_score:.2f}%",
                        "icon": "⚖️",
                        "tone": "green"
                    },
                    {
                        "label": "Semantic AI Score",
                        "value": f"{semantic_score:.2f}%",
                        "icon": "🧠",
                        "tone": "purple"
                    },
                    {
                        "label": "Section Completeness",
                        "value": f"{resume_strength_score:.2f}%",
                        "icon": "🧾",
                        "tone": "orange"
                    },
                    {
                        "label": "Skills Found",
                        "value": str(len(found_skills)),
                        "icon": "✨",
                        "tone": "pink"
                    },
                    {
                        "label": "Missing Skills",
                        "value": str(len(missing_skills)),
                        "icon": "🧩",
                        "tone": "red"
                    }
                ]
            )

            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                [
                    "📌 Executive Summary",
                    "🎯 Skill Analysis",
                    "🧾 Resume Quality",
                    "🚀 Role Recommendations",
                    "📥 Reports"
                ]
            )

            with tab1:
                render_tab_banner(
                    "📌",
                    "Executive Summary",
                    "A color-coded overview of score composition, candidate decision, and resume evidence.",
                    "purple"
                )

                summary_left, summary_right = st.columns([1.25, 0.75])

                with summary_left:
                    st.markdown("### Score Composition")
                    render_score_breakdown(
                        final_ats_score,
                        ats_score,
                        semantic_score,
                        resume_strength_score
                    )

                    with st.expander("View extracted resume text"):
                        st.text_area(
                            "Resume Content",
                            resume_text,
                            height=460,
                            label_visibility="collapsed"
                        )

                with summary_right:
                    context_text = (
                        f"Selected Domain: {selected_domain}"
                        if user_type == "Student"
                        else f"Requirement Type: {requirement_type}"
                    )
                    render_status_panel(
                        candidate_status,
                        final_ats_score,
                        context_text
                    )

                    if user_type == "HR" and requirement_type == "Job Description":
                        st.metric("Job Description Match", f"{final_ats_score:.2f}%")

            with tab2:
                render_tab_banner(
                    "🎯",
                    "Skill Analysis",
                    "Blue represents detected skills, green confirms matches, and red highlights gaps.",
                    "cyan"
                )

                skill_col1, skill_col2, skill_col3 = st.columns(3)

                with skill_col1:
                    render_colored_chip_card(
                        "Extracted Skills",
                        "🔎",
                        found_skills,
                        "blue",
                        "primary",
                        "All technical and soft skills discovered in the uploaded resume.",
                        "No skills detected"
                    )

                with skill_col2:
                    render_colored_chip_card(
                        "Matched Skills",
                        "✅",
                        matched_skills,
                        "green",
                        "success",
                        "Skills that directly satisfy the selected job requirement.",
                        "No matched skills"
                    )

                with skill_col3:
                    render_colored_chip_card(
                        "Missing Skills",
                        "⚠️",
                        missing_skills,
                        "red",
                        "danger",
                        "Important target skills that are not clearly demonstrated.",
                        "No missing skills"
                    )

                st.markdown("### Skill Match Distribution")
                chart_left, chart_right = st.columns([0.9, 1.1])

                with chart_left:
                    fig = create_pie_chart(
                        len(matched_skills),
                        len(missing_skills),
                        dark=True
                    )
                    st.pyplot(fig, width="stretch")
                    plt.close(fig)

                with chart_right:
                    render_color_explainer(required_skills)

            with tab3:
                render_tab_banner(
                    "🧾",
                    "Resume Quality",
                    "Green confirms strong resume structure, while red and gold identify improvement areas.",
                    "amber"
                )

                quality_left, quality_right = st.columns(2)

                with quality_left:
                    render_colored_chip_card(
                        "Found Resume Sections",
                        "🟢",
                        found_sections,
                        "green",
                        "success",
                        "Standard ATS-friendly sections detected in the resume.",
                        "No standard sections found"
                    )

                with quality_right:
                    render_colored_chip_card(
                        "Missing Resume Sections",
                        "🔴",
                        missing_sections,
                        "red",
                        "danger",
                        "Sections that may improve completeness and recruiter readability.",
                        "No important sections missing"
                    )

                st.markdown("### Personalized Improvement Plan")
                render_recommendation_items(improvement_suggestions)

            with tab4:
                render_tab_banner(
                    "🚀",
                    "Role Recommendations",
                    "Compare your strongest career matches using profile evidence and skill overlap.",
                    "pink"
                )

                st.markdown("### Top Role Matches")
                render_role_cards(top_3_jobs)

                recommendation_df = pd.DataFrame(
                    [
                        {
                            "Job Role": job,
                            "Match Score": score,
                            "Priority": (
                                "High" if score >= 80
                                else "Medium" if score >= 60
                                else "Low"
                            )
                        }
                        for job, score in sorted_jobs
                    ]
                )

                chart_view = st.segmented_control(
                    "Roles shown in chart",
                    options=["Top 5", "Top 8", "All"],
                    default="Top 8",
                    key="role_chart_view"
                )

                if chart_view == "Top 5":
                    chart_jobs = sorted_jobs[:5]
                elif chart_view == "All":
                    chart_jobs = sorted_jobs
                else:
                    chart_jobs = sorted_jobs[:8]

                render_interactive_job_chart(chart_jobs)

                with st.expander("View complete role ranking table"):
                    st.dataframe(
                        recommendation_df,
                        width="stretch",
                        hide_index=True
                    )

            with tab5:
                render_tab_banner(
                    "📥",
                    "Report Center",
                    "Export the complete analysis as a spreadsheet or polished PDF.",
                    "green"
                )

                csv_report = create_single_csv_report(
                    user_type=user_type,
                    requirement_type=(
                        requirement_type if user_type == "HR" else "Job Domain"
                    ),
                    final_ats_score=final_ats_score,
                    ats_score=ats_score,
                    semantic_score=semantic_score,
                    resume_strength_score=resume_strength_score,
                    candidate_status=candidate_status,
                    found_sections=found_sections,
                    missing_sections=missing_sections,
                    found_skills=found_skills,
                    required_skills=required_skills,
                    matched_skills=matched_skills,
                    missing_skills=missing_skills,
                    top_3_jobs=top_3_jobs,
                    sorted_jobs=sorted_jobs,
                    job_description=job_description,
                    improvement_suggestions=improvement_suggestions
                )

                pdf_report = create_single_pdf_report(
                    user_type=user_type,
                    requirement_type=(
                        requirement_type if user_type == "HR" else "Job Domain"
                    ),
                    selected_domain=selected_domain,
                    uploaded_file_name=uploaded_file.name,
                    final_ats_score=final_ats_score,
                    ats_score=ats_score,
                    semantic_score=semantic_score,
                    resume_strength_score=resume_strength_score,
                    candidate_status=candidate_status,
                    found_sections=found_sections,
                    missing_sections=missing_sections,
                    found_skills=found_skills,
                    required_skills=required_skills,
                    matched_skills=matched_skills,
                    missing_skills=missing_skills,
                    top_3_jobs=top_3_jobs,
                    sorted_jobs=sorted_jobs,
                    improvement_suggestions=improvement_suggestions,
                    resume_text=resume_text,
                    job_description=job_description
                )

                report_left, report_right = st.columns(2)

                with report_left:
                    render_html(
                        '''
                        <div class="report-card report-single-csv">
                            <div class="report-icon">📊</div>
                            <div class="report-title">ATS Analysis CSV</div>
                            <div class="report-copy">
                                Download every score, skill, role recommendation,
                                section check, and improvement suggestion.
                            </div>
                        </div>
                        '''
                    )
                    st.download_button(
                        label="Download ATS CSV",
                        data=csv_report,
                        file_name="ATS_Resume_Report.csv",
                        mime="text/csv"
                    )

                with report_right:
                    render_html(
                        '''
                        <div class="report-card report-single-pdf">
                            <div class="report-icon">📄</div>
                            <div class="report-title">Premium Resume PDF</div>
                            <div class="report-copy">
                                Download a polished multi-page PDF with score cards,
                                skill analysis, charts, recommendations, and resume text.
                            </div>
                        </div>
                        '''
                    )
                    st.download_button(
                        label="Download Premium PDF",
                        data=pdf_report,
                        file_name="Premium_ATS_Resume_Report.pdf",
                        mime="application/pdf"
                    )

    else:
        render_empty_state(is_bulk=False)