"""Original ResumeIQ interface styles.

The CSS below is copied from the user's original app.py without redesigning it.
"""

import streamlit as st

ORIGINAL_CSS = r'''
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

    
'''


def load_custom_css():
    """Load the original ResumeIQ CSS into the Streamlit application."""
    st.markdown(
        f"<style>\n{ORIGINAL_CSS}\n</style>",
        unsafe_allow_html=True,
    )


def get_style_configuration():
    """Return basic information about the loaded interface theme."""
    return {
        "theme_name": "Original ResumeIQ Theme",
        "css_loaded": bool(ORIGINAL_CSS.strip()),
        "css_characters": len(ORIGINAL_CSS),
    }
