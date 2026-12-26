
import streamlit as st


# ============================================================
# SKILLBRIDGE AI - CENTRAL DESIGN SYSTEM
# Consistent styling for every page
# ============================================================


def apply_global_styles():

    st.markdown(
        """
        <style>

        /* =====================================================
           01. GLOBAL COLOUR VARIABLES
           ===================================================== */

        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        :root {
            --background: #EDF3FB;
            --surface: #FFFFFF;
            --surface-soft: #E4EDF8;

            --primary: #087E8B;
            --primary-dark: #08636D;
            --primary-deep: #155E63;
            --primary-light: #DCEFF0;

            --heading: #123B6D;
            --text: #334155;
            --muted: #64748B;

            --border: #D3DFED;

            --font: 'Inter', sans-serif;

            --radius: 16px;
            --button-radius: 12px;

            --shadow: 0 4px 16px rgba(18, 59, 109, 0.07);
        }


        /* =====================================================
           02. GLOBAL APPLICATION BACKGROUND
           ===================================================== */

        html,
        body,
        .stApp {
            font-family: var(--font) !important;
            background: var(--background) !important;
            color: var(--text) !important;
        }

        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background: var(--background) !important;
        }

        .block-container {
            max-width: 1440px;
            padding-top: 2rem;
            padding-bottom: 3rem;
            padding-left: 5%;
            padding-right: 5%;
        }


        /* =====================================================
           03. REMOVE SIDEBAR GLOBALLY
           ===================================================== */

        [data-testid="stSidebar"] {
            display: none !important;
        }

        [data-testid="stSidebarCollapsedControl"] {
            display: none !important;
        }

        [data-testid="stSidebarNav"] {
            display: none !important;
        }


        /* =====================================================
           04. HEADER AND TOP NAVIGATION
           ===================================================== */

        header[data-testid="stHeader"] {
            background: var(--background) !important;
        }

        [data-testid="stTopNav"] {
            background: var(--surface) !important;
            border-bottom: 1px solid var(--border);
        }

        [data-testid="stTopNav"] a {
            color: var(--heading) !important;
            font-weight: 700 !important;
            border-radius: 10px;
        }

        [data-testid="stTopNav"] a:hover {
            background: var(--primary-light) !important;
            color: var(--primary-dark) !important;
        }


        /* =====================================================
           05. GLOBAL HEADINGS
           ===================================================== */

        h1,
        h2,
        h3,
        h4,
        h5,
        h6 {
            color: var(--heading) !important;
            font-family: var(--font) !important;
            font-weight: 800 !important;
        }

        h1 {
            font-size: clamp(30px, 3.5vw, 44px) !important;
            line-height: 1.2 !important;
            letter-spacing: -1px;
        }

        h2 {
            font-size: clamp(23px, 2.5vw, 31px) !important;
            line-height: 1.3 !important;
        }

        h3 {
            font-size: 21px !important;
            line-height: 1.4 !important;
        }

        h4,
        h5,
        h6 {
            font-size: 17px !important;
        }


        /* =====================================================
           06. BODY TEXT
           ===================================================== */

        p,
        li,
        label {
            color: var(--text);
            line-height: 1.7;
        }

        [data-testid="stMarkdownContainer"] p {
            color: var(--text);
            font-size: 0.96rem;
        }

        strong,
        b {
            color: inherit;
            font-weight: 800 !important;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--muted) !important;
            font-size: 0.84rem;
        }

        a {
            color: var(--primary-dark) !important;
            font-weight: 600;
        }


        /* =====================================================
           07. PRIMARY BUTTONS
           All buttons use teal shades
           ===================================================== */

        .stButton > button,
        .stFormSubmitButton > button,
        .stDownloadButton > button,
        .stLinkButton > a,
        [data-testid="stPageLink"] a {

            background: var(--primary) !important;
            color: #FFFFFF !important;

            border: 1px solid var(--primary) !important;
            border-radius: var(--button-radius) !important;

            min-height: 43px;
            padding: 9px 22px;

            font-family: var(--font) !important;
            font-size: 0.92rem !important;
            font-weight: 700 !important;

            box-shadow: none !important;

            transition: all 0.2s ease;
        }

        .stButton > button *,
        .stFormSubmitButton > button *,
        .stDownloadButton > button *,
        .stLinkButton > a *,
        [data-testid="stPageLink"] a * {
            color: #FFFFFF !important;
            font-weight: 700 !important;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover,
        .stDownloadButton > button:hover,
        .stLinkButton > a:hover,
        [data-testid="stPageLink"] a:hover {

            background: var(--primary-dark) !important;
            border-color: var(--primary-dark) !important;
            color: #FFFFFF !important;
        }

        .stButton > button:focus,
        .stFormSubmitButton > button:focus {
            border-color: var(--primary-deep) !important;
            box-shadow: 0 0 0 3px rgba(8, 126, 139, 0.2) !important;
        }

        button:disabled {
            opacity: 0.55 !important;
            cursor: not-allowed !important;
        }


        /* =====================================================
           08. SECONDARY BUTTONS
           Softer teal appearance
           ===================================================== */

        button[kind="secondary"],
        button[data-testid="stBaseButton-secondary"] {

            background: var(--primary-light) !important;
            color: var(--primary-dark) !important;
            border: 1px solid #A9D4D7 !important;
        }

        button[kind="secondary"] *,
        button[data-testid="stBaseButton-secondary"] * {
            color: var(--primary-dark) !important;
            font-weight: 700 !important;
        }

        button[kind="secondary"]:hover,
        button[data-testid="stBaseButton-secondary"]:hover {
            background: #CBE5E7 !important;
            border-color: var(--primary) !important;
        }


        /* =====================================================
           09. CARDS AND CONTAINERS
           ===================================================== */

        [data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--surface) !important;
            border: 1px solid var(--border) !important;
            border-radius: var(--radius) !important;
            box-shadow: var(--shadow);
        }

        .feature-card,
        .step-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            box-shadow: var(--shadow);
            padding: 22px;
        }

        .feature-card {
            min-height: 165px;
        }

        .step-card {
            min-height: 150px;
        }

        .feature-title,
        .step-title {
            color: var(--heading) !important;
            font-weight: 800 !important;
            font-size: 1.1rem;
        }

        .feature-description,
        .step-description {
            color: var(--muted) !important;
            line-height: 1.7;
        }

        .feature-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            background: var(--primary-light);
            color: var(--primary-dark);
            width: 48px;
            height: 48px;
            border-radius: 13px;
            font-size: 25px;
            margin-bottom: 12px;
        }

        .step-number {
            color: var(--primary-dark) !important;
            font-weight: 800;
            letter-spacing: 1px;
        }


        /* =====================================================
           10. HERO SECTIONS
           ===================================================== */

        .hero {
            background: var(--surface) !important;
            border: 1px solid var(--border);
            border-left: 5px solid var(--primary);
            border-radius: 20px;
            padding: clamp(22px, 4vw, 42px);
            margin-bottom: 25px;
            box-shadow: var(--shadow);
        }

        .hero h1 {
            color: var(--heading) !important;
        }

        .hero p {
            color: var(--text) !important;
            font-size: 1rem;
            line-height: 1.8;
        }

        .hero-badge {
            display: inline-block;
            background: var(--primary-light);
            color: var(--primary-dark) !important;
            border-radius: 30px;
            padding: 7px 14px;
            font-size: 0.78rem;
            font-weight: 800;
        }


        /* =====================================================
           11. METRICS
           ===================================================== */

        [data-testid="stMetric"] {
            background: var(--surface) !important;
            border: 1px solid var(--border) !important;
            border-radius: var(--radius) !important;
            padding: 18px !important;
            box-shadow: var(--shadow);
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricLabel"] p {
            color: var(--muted) !important;
            font-weight: 600 !important;
        }

        [data-testid="stMetricValue"] {
            color: var(--primary-dark) !important;
            font-weight: 800 !important;
        }


        /* =====================================================
           12. INPUTS AND DROPDOWNS
           ===================================================== */

        [data-baseweb="input"],
        [data-baseweb="textarea"],
        [data-baseweb="select"] > div {
            background: var(--surface) !important;
            border-radius: 11px !important;
            border-color: var(--border) !important;
        }

        input,
        textarea {
            color: var(--heading) !important;
        }

        [data-testid="stWidgetLabel"],
        [data-testid="stWidgetLabel"] p {
            color: var(--heading) !important;
            font-weight: 700 !important;
        }


        /* =====================================================
           13. TABS
           ===================================================== */

        [data-baseweb="tab"] {
            color: var(--heading) !important;
            font-weight: 700 !important;
        }

        [data-baseweb="tab-highlight"] {
            background: var(--primary) !important;
        }


        /* =====================================================
           14. EXPANDERS
           ===================================================== */

        [data-testid="stExpander"] {
            background: var(--surface) !important;
            border: 1px solid var(--border) !important;
            border-radius: 13px !important;
        }

        [data-testid="stExpander"] summary {
            color: var(--heading) !important;
            font-weight: 700 !important;
        }


        /* =====================================================
           15. TABLES
           ===================================================== */

        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            border: 1px solid var(--border);
            border-radius: 12px;
            overflow: hidden;
        }


        /* =====================================================
           16. IMAGES
           ===================================================== */

        [data-testid="stImage"] img {
            border-radius: var(--radius);
        }


        /* =====================================================
           17. ALERTS AND STATUS MESSAGES
           ===================================================== */

        [data-testid="stAlert"] {
            border-radius: 12px !important;
        }


        /* =====================================================
           18. DIVIDERS
           ===================================================== */

        hr {
            border-color: var(--border) !important;
        }


        /* =====================================================
           19. FOOTER
           ===================================================== */

        .skillbridge-footer {
            text-align: center;
            color: var(--muted) !important;
            font-size: 0.84rem;
            margin-top: 42px;
            padding: 22px 10px;
            border-top: 1px solid var(--border);
            line-height: 1.8;
        }

        .skillbridge-footer strong {
            color: var(--primary-dark) !important;
            font-weight: 800;
        }


        /* =====================================================
           20. DASHBOARD COMPATIBILITY
           Preserve existing dashboard container keys
           ===================================================== */

        .st-key-dashboard_title h1 {
            text-align: center;
            color: var(--heading) !important;
            font-weight: 800 !important;
        }

        .st-key-dashboard_title p {
            text-align: center;
            color: var(--muted) !important;
        }

        .st-key-dashboard_hero {
            background: var(--surface) !important;
            border: 1px solid var(--border);
            border-left: 5px solid var(--primary);
            border-radius: 16px;
            padding: 20px;
        }

        .st-key-dashboard_hero h1,
        .st-key-dashboard_hero h2 {
            color: var(--heading) !important;
            font-weight: 800 !important;
        }

        .st-key-dashboard_hero p {
            color: var(--text) !important;
            line-height: 1.8;
        }

        .st-key-dashboard_hero img {
            object-fit: contain;
            border-radius: 14px;
        }

        .st-key-dashboard_sections h2 {
            color: var(--heading) !important;
            font-weight: 800 !important;
        }

        .st-key-dashboard_assessment,
        .st-key-dashboard_skillgap,
        .st-key-dashboard_roadmap,
        .st-key-dashboard_journey {
            background: var(--surface) !important;
            border: 1px solid var(--border);
            border-top: 4px solid var(--primary);
            border-radius: 14px;
            padding: 16px;
        }

        .st-key-dashboard_assessment h3,
        .st-key-dashboard_skillgap h3,
        .st-key-dashboard_roadmap h3 {
            color: var(--heading) !important;
            font-weight: 800 !important;
        }

        .st-key-dashboard_motivation {
            background: var(--primary-dark) !important;
            border-radius: 15px;
            padding: 20px;
        }

        .st-key-dashboard_motivation h3 {
            color: #FFFFFF !important;
            font-weight: 800 !important;
        }

        .st-key-dashboard_motivation p {
            color: #FFFFFF !important;
        }


        /* =====================================================
           21. RESPONSIVE DESIGN
           ===================================================== */

        @media (max-width: 768px) {

            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
                padding-top: 1.5rem;
            }

            h1 {
                font-size: 29px !important;
            }

            h2 {
                font-size: 23px !important;
            }

            h3 {
                font-size: 19px !important;
            }

            .hero {
                padding: 20px;
            }

            .feature-card,
            .step-card {
                padding: 17px;
                min-height: auto;
            }

            .st-key-dashboard_hero {
                padding: 15px !important;
            }

        }

        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# GLOBAL FOOTER
# ============================================================

def render_footer():

    st.markdown(
        """
        <div class="skillbridge-footer">
            <strong>SkillBridge AI</strong>
            <br>
            AI-Powered Skill Gap Analysis & Career Readiness
            <br>
            Class 12 AI Project
        </div>
        """,
        unsafe_allow_html=True,
    )
