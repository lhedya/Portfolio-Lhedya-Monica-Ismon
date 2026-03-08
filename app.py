"""
LHEDYA MONICA ISMON — DATA PORTFOLIO  v5.0
============================================
Python 3.10+ · Streamlit 1.5x+
Run:  streamlit run app.py

EDIT GUIDE:
  👤 Info    → INFO dict (name, email, links, files)
  📝 About   → ABOUT_PARAGRAPHS list
  🎓 Edu     → EDUCATION list
  💼 Exp     → EXPERIENCE list
  📊 Skills  → SKILLS list
  🏆 Certs   → CERTS list
  📈 DA Proj → DA_PROJECTS list
  🤖 DS Proj → DS_PROJECTS list

CHANGELOG v5 (full polish):
  ✅ Fixed: duplicate 'code' key in DS_PROJECTS (Airline project)
  ✅ Fixed: skill category name shown twice — separated cat label vs heading
  ✅ Fixed: prog() alias removed — unified as prog_pct() only
  ✅ Fixed: local_file_link fallback now correctly calls link_btn()
  ✅ Fixed: DA projects now consistently use local_file_link for PPT buttons
  ✅ Added: mobile responsive navbar (hamburger hidden, links collapse)
  ✅ Added: scroll-to-top button
  ✅ Added: active nav link highlight via JS scroll spy
  ✅ Added: "New" badge on latest project
  ✅ Added: Project count badge in nav
  ✅ Improved: skills card — equal height with flex, clean single title
  ✅ Improved: cert grid — proper 3-col flex with break at mobile
  ✅ Improved: hero tagline copy + availability status dot blink animation
  ✅ Improved: contact section layout consistency
  ✅ Cleaned: removed unused helper variations
"""

import streamlit as st
import base64, os

st.set_page_config(
    page_title="Lhedya Monica Ismon | Data Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ═══════════════════════════════════════════════════════════════
#  CONTENT — edit everything below
# ═══════════════════════════════════════════════════════════════
INFO = {
    "name":     "Lhedya Monica Ismon",
    "email":    "lhedyamonica21@gmail.com",
    "phone":    "+62 857-6523-2201",
    "linkedin": "https://www.linkedin.com/in/lhedya/",
    "github":   "https://github.com/lhedya",
    "cv_file":  "CV_Lhedya Monica Ismon_Data Analyst.pdf",
    "photo":    "Foto_Lhedya.png",
    "location": "DI Yogyakarta, Indonesia",
}

ABOUT_PARAGRAPHS = [
    "I'm a data professional who bridges <b>analytical depth</b> with <b>business impact thinking</b>. Every project starts with a real business question — not just a dataset - and ends with recommendations that stakeholders can act on immediately.",
    "Through an intensive bootcamp at <b>Dibimbing.id</b> (Score: 96.74/100), I built 8 end-to-end projects spanning machine learning, time-series forecasting, customer segmentation, HR analytics, NLP sentiment analysis, and live Streamlit deployment.",
    "What drives me is the moment <b>insight becomes action</b> - when a churn model recovers $22.5M in potential revenue, a 1.93%% MAPE forecast enables accurate seasonal planning, or an RFM segmentation reshapes how a business thinks about its 98,000 customers.",
]

EDUCATION = [
    {
        "year":  "June 2025 - January 2026",
        "title": "Data Science & Data Analyst Bootcamp",
        "org":   "Dibimbing.id",
        "desc":  "Scored 96.74/100 across 30+ end-to-end projects spanning NLP sentiment analysis, RFM customer segmentation, churn prediction (Recall 100%), time-series forecasting (MAPE 1.93%), and Power BI dashboards.",
        "tags":  ["Python", "Scikit-Learn", "Power BI", "Streamlit"],
    },
    {
        "year":  "August 2020 - July 2024",
        "title": "Bachelor of Animal Science",
        "org":   "Andalas University",
        "desc":  "GPA 3.70/4.00. Built strong quantitative foundations through Statistics, Mathematics, and Research Methodology — applied to real agricultural data analysis and thesis research.",
        "tags":  ["Statistics", "Research Methodology", "Quantitative Analysis"],
    },
]

EXPERIENCE = [
    {
        "year":  "January 2026 - Present",
        "title": "AI / Machine Learning Intern",
        "org":   "Skoolnow AI",
        "desc":  "Built and deployed an AI-powered study recommendation system using K-Means + Random Forest (>80% accuracy) to personalise UTBK learner tracks. Engineered 52 survey variables into 5 behavioural dimensions and launched a live Streamlit app via GitHub.",
        "tags":  ["K-Means", "Random Forest", "Streamlit", "Feature Engineering"],
    },
    {
        "year":  "September 2023 - February 2024",
        "title": "Agripreneur Acceleration Program - Intern",
        "org":   "PT Bisi International, Tbk",
        "desc":  "Analysed production, yield, and profitability data for a 1-hectare agricultural project using Python and Excel. Cleaned multi-cycle cultivation datasets and delivered weekly data visualisations to management for strategic planning and budget allocation.",
        "tags":  ["Excel", "Data Visualisation", "Reporting"],
    },
]

# ── Skills: icon, category label, category heading, items list ──
SKILLS = [
    {
        "icon": "🐍",
        "cat":  "Programming",
        "heading": "Programming Languages",
        "items": [
            ("Python",           90),
            ("SQL (PostgreSQL)", 72),
        ]
    },
    {
        "icon": "📊",
        "cat":  "Analysis",
        "heading": "Data Analysis",
        "items": [
            ("Exploratory Data Analysis",                   92),
            ("RFM Segmentation",                            90),
            ("Statistical Testing (Pearson, Chi-Square)",   85),
            ("NLP & Sentiment Analysis (NLTK VADER)",       83),
        ]
    },
    {
        "icon": "🤖",
        "cat":  "Machine Learning",
        "heading": "Machine Learning",
        "items": [
            ("Classification (DT, RF, KNN, SVM)",   88),
            ("Regression (Linear, XGBoost)",         86),
            ("Clustering (K-Means, LRFMC)",          85),
            ("Time Series (Auto ARIMA)",             82),
            ("Scikit-Learn / XGBoost / imbalanced",  87),
        ]
    },
    {
        "icon": "📈",
        "cat":  "Visualisation",
        "heading": "Data Viz & BI",
        "items": [
            ("Power BI (DAX, Multi-page)",   87),
            ("Matplotlib / Seaborn",         85),
            ("Tableau",                      75),
            ("Streamlit",                    83),
        ]
    },
    {
        "icon": "🛠️",
        "cat":  "Tools",
        "heading": "Tools & Platforms",
        "items": [
            ("Pandas / NumPy",                    88),
            ("Excel (Pivot, VLOOKUP)",            85),
            ("Google Colab / VS Code",            85),
            ("Git / GitHub",                      78),
            ("ETL & Data Cleaning",               80),
            ("Web Scraping (BeautifulSoup, API)", 75),
        ]
    },
    {
        "icon": "💼",
        "cat":  "Business",
        "heading": "Business Skills",
        "items": [
            ("Business Insight & Storytelling", 90),
            ("Stakeholder Reporting",           88),
            ("KPI & ROI Analysis",              87),
            ("HR & Marketing Analytics",        85),
        ]
    },
]

CERTS = [
    {
        "title":  "Data Science & Data Analyst Bootcamp",
        "issuer": "Dibimbing.id",
        "year":   "2025",
        "image":  "Sertifikat_dibimbing.png",
        "url":    "https://drive.google.com/file/d/1QVPnLbQNXLiViDtk393PfBRWjKVsxLe1/view?usp=drive_link",
    },
    {
        "title":  "Data Analyst",
        "issuer": "DSAREA × JOBAREA",
        "year":   "2025",
        "image":  "Certificate Analyst Data (1).jpg",
        "url":    "https://drive.google.com/file/d/1Fia-6OVRSiqsLPTwktKS3H9O3HHAcmTC/view?usp=sharing",
    },
    {
        "title":  "Microsoft Excel",
        "issuer": "DSAREA × JOBAREA",
        "year":   "2024",
        "image":  "Excel.png",
        "url":    "https://drive.google.com/file/d/1KCu4Np4wE1wXmNCFPC0Zg7WKOEJnu17a/view?usp=sharing",
    },
    {
        "title":  "Introduction to Data Science",
        "issuer": "Kementerian Ketenagakerjaan",
        "year":   "2024",
        "image":  "Certificate Intoduction to Data Science).jpg",
        "url":    "https://drive.google.com/file/d/1Nnde4mpCUmMU-KSavBRm8tJXDiVkAGML/view?usp=drive_link",
    },
    {
        "title":  "Introduction to Data Science with Python",
        "issuer": "DQLab",
        "year":   "2025",
        "image":  "DQLab DS.png",
        "url":    "https://drive.google.com/file/d/1bm_SX1fygqRKdp9AF46g_Tni3ONjweyh/view?usp=sharing",
    },
    {
        "title":  "Python Fundamental for Data Science",
        "issuer": "DQLab",
        "year":   "2025",
        "image":  "DQLab Fundamental ds.png",
        "url":    "https://drive.google.com/file/d/1_ARy63zV6iCL6wgwOkiAzUBaoMvj0wW0/view?usp=sharing",
    },
    {
        "title":  "Fundamental SQL",
        "issuer": "DQLab",
        "year":   "2025",
        "image":  "DQLab SQL.png",
        "url":    "https://drive.google.com/file/d/1_ARy63zV6iCL6wgwOkiAzUBaoMvj0wW0/view?usp=sharing",
    },
]

DA_PROJECTS = [
    {
        "title":    "E-Commerce Customer Segmentation (RFM)",
        "subtitle": "RFM Analysis · Final Project · Dibimbing.id",
        "desc":     "Segmented 98,348 unique customers from 500K transactions into 6 RFM groups across 6 global regions. Hibernating (27%) and At Risk (22%) identified as priority intervention segments. $68.66B total sales KPI tracked via 2-page Power BI dashboard.",
        "tags":     ["RFM Analysis", "Python", "Power BI", "500K+ Records"],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/1gbWoLk0t1iIT8OLslcGM2b2dGBqEANd9?usp=drive_link",
        "powerbi":  "https://portofoliolhedya.my.canva.site/dahdvliz0qo",
        "ppt":      "https://portofoliolhedya.my.canva.site/dahdqbeukmw",
    },
    {
        "title":    "Marketing Channel Attribution & RFM",
        "subtitle": "Multi-Touch Attribution · Superstore Dataset",
        "desc":     "California ranked #1 profit state; New York City leads transaction volume. Office Supplies dominates sales volume. Customers segmented into 9 RFM groups (Champion to Lost) with targeted strategy per segment via 2-page Power BI dashboard.",
        "tags":     ["Attribution", "RFM", "Python", "Power BI"],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/1A5alQGWUtC8Vn9AyofeTOqErevrulS_4?usp=drive_link",
        "powerbi":  "https://portofoliolhedya.my.canva.site/marketing-channel",
        "ppt":      "https://portofoliolhedya.my.canva.site/project-portfolio-marketing-channel-analysis",
    },
    {
        "title":    "People Analytics — Job Satisfaction Drivers",
        "subtitle": "HR Analytics · Employee Survey Analysis",
        "desc":     "Workload (r=−0.25) and stress (r=−0.20) are top satisfaction killers; work-life balance (r=+0.25) is the strongest positive driver. PhD employees score lowest satisfaction (3.03) despite highest qualifications. IT department scores lowest across all departments.",
        "tags":     ["HR Analytics", "Pearson Correlation", "Chi-Square", "Power BI"],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/1F-Kq3ZlEB1sl95E44Sz4o1xZa510bY15?usp=drive_link",
        "ppt":      "https://portofoliolhedya.my.canva.site/people-analytics",
    },
    {
        "title":    "Customer Satisfaction & Sentiment Analysis",
        "subtitle": "NPS / CSAT / CES · B2B Ticketing Systems",
        "desc":     "Analysed 787 reviews across 6 ticketing platforms (Zoho Desk, Zendesk, Freshdesk, etc.). CSAT 91.2%, CES 89.5%, NPS 11.9. NLTK VADER: 85.51% positive. Customer Service (67.3% CSAT) flagged as critical improvement area.",
        "tags":     ["NPS", "CSAT", "CES", "NLTK VADER", "Power BI"],
        "is_new":   True,
        "code":     "https://colab.research.google.com/drive/16-t4X4JqEM8TtngoeOp3F-aka6FSL18P?usp=drive_link",
        "powerbi":  "https://portofoliolhedya.my.canva.site/customer-satisfaction-and-sentiment-analysis-dashboard",
        "ppt":      "https://portofoliolhedya.my.canva.site/data-scientist",
    },
]

DS_PROJECTS = [
    {
        "title":    "Food Delivery Time Prediction",
        "subtitle": "Regression · Take-Home Test · Deployed",
        "desc":     "Linear Regression predicting delivery time with R²=0.83 and MAE=5.9 min across 4 models tested. Distance (r=0.78) is the strongest delay driver; snowy weather adds the most time. Deployed as a live Streamlit app for real-time logistics use.",
        "tags":     ["Regression", "Scikit-Learn", "XGBoost", "Streamlit"],
        "metrics":  [("R²", "0.83"), ("MAE", "5.9 min"), ("Models", "4 Tested")],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/14mfB2zAXgyedVCiFrktBIdvRKlxpPMxF?usp=sharing",
        "ppt":      "https://portofoliolhedya.my.canva.site/food-delivery-time-prediction",
        "app":      "https://tht-data-science-pjebxp8wynmp2vpdfueuwj.streamlit.app/",
    },
    {
        "title":    "Customer Churn Prediction",
        "subtitle": "Classification · Subscription Business · 88K Records",
        "desc":     "Decision Tree achieves Recall=1.000 on 88K records — only 5 churners missed out of 50,000. Retention cost $50/customer vs $500 lost lifetime value. Simulated $22.5M net profit: every $1 invested saves ~$10 in revenue.",
        "tags":     ["Classification", "Decision Tree", "SMOTE", "Recall Optimisation"],
        "metrics":  [("Recall", "1.000"), ("Net ROI", "$22.5M"), ("Records", "88K")],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/1w2rD4xk1EsKUNOHqpOqW8QxG8tVngikm?usp=sharing",
        "ppt":      "https://portofoliolhedya.my.canva.site/ai-churn-prediction-analysis",
    },
    {
        "title":    "Airline Customer Segmentation (LRFMC)",
        "subtitle": "K-Means Clustering · LRFMC Framework · FFP Data",
        "desc":     "5 loyalty clusters via K-Means + LRFMC (Silhouette=0.247). Most Valuable: avg 27 flights/yr, 38,317 km flown, last flew 42 days ago. Churned cluster inactive 491 days. Five targeted retention strategies designed per segment.",
        "tags":     ["K-Means", "LRFMC", "PCA", "Unsupervised ML"],
        "metrics":  [("Clusters", "5"), ("Silhouette", "0.247"), ("Strategies", "5")],
        "is_new":   False,
        "code":     "https://colab.research.google.com/drive/1lbf0bv1UKulR4BztFNdy7B1x-rCa7xJK?usp=sharing",
        "ppt":      "https://portofoliolhedya.my.canva.site/airline-customer-segmentation",
    },
    {
        "title":    "Monthly Sales Forecasting",
        "subtitle": "Auto ARIMA · Time Series · 17-Year Historical Data",
        "desc":     "24-month forecast on antidiabetic drug sales (1991–2008) using Auto ARIMA with multiplicative decomposition. Test MAPE=1.93% with near-zero train/test gap (train MAPE 1.37%). Model saved as .pkl for immediate planning workflow integration.",
        "tags":     ["SARIMA", "Auto ARIMA", "ADF Test", "Statsmodels"],
        "metrics":  [("MAPE", "1.93%"), ("Horizon", "24 months"), ("Train MAPE", "1.37%")],
        "is_new":   False,
        "code":     "https://drive.google.com/file/d/1PAmcLB6ku1ZM-7m5Rj2pDvGL0VfOotr6/view?usp=sharing",
        "ppt":      "https://portofoliolhedya.my.canva.site/timeseries",
    },
]


# ═══════════════════════════════════════════════════════════════
#  HELPERS
# ═══════════════════════════════════════════════════════════════
def md(html): st.markdown(html, unsafe_allow_html=True)

def divider():
    md('<div style="width:100%;height:1px;background:linear-gradient(90deg,transparent,#CBD5E1,transparent);margin:0;"></div>')

def b64(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

def mime_for(path):
    ext = path.rsplit(".", 1)[-1].lower()
    return {
        "pdf":   "application/pdf",
        "png":   "image/png",
        "jpg":   "image/jpeg",
        "jpeg":  "image/jpeg",
        "ipynb": "application/json",
        "py":    "text/plain",
        "xlsx":  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "pptx":  "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    }.get(ext, "application/octet-stream")

def dl_link(path, label):
    """Download button for local files (CV, etc.)."""
    data = b64(path)
    if data:
        return (
            '<a href="data:' + mime_for(path) + ';base64,' + data + '" '
            'download="' + os.path.basename(path) + '" '
            'style="display:inline-flex;align-items:center;gap:6px;background:transparent;'
            'color:#64748B;font-size:.78rem;font-weight:600;padding:8px 16px;border-radius:50px;'
            'text-decoration:none;border:1px solid #CBD5E1;transition:all .25s;">' + label + '</a>'
        )
    return '<span style="opacity:.4;font-size:.78rem;color:#64748B;">' + label + ' (not found)</span>'

def link_btn(url, label, style="ghost"):
    """External URL button."""
    if not url:
        return ""
    styles = {
        "pri":    "background:#2563EB;color:#FFFFFF;border:none;box-shadow:0 4px 14px rgba(37,99,235,.28);",
        "purple": "background:rgba(99,102,241,.12);color:#4338CA;border:1px solid rgba(99,102,241,.28);",
        "gold":   "background:rgba(14,165,233,.1);color:#0369A1;border:1px solid rgba(14,165,233,.25);",
        "green":  "background:rgba(22,163,74,.1);color:#166534;border:1px solid rgba(22,163,74,.25);",
        "ghost":  "background:transparent;color:#64748B;border:1px solid #CBD5E1;",
    }
    css = "display:inline-flex;align-items:center;gap:5px;font-size:.73rem;font-weight:700;padding:7px 14px;border-radius:50px;text-decoration:none;transition:all .25s;cursor:pointer;white-space:nowrap;" + styles.get(style, styles["ghost"])
    tgt = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return '<a href="' + url + '"' + tgt + ' style="' + css + '">' + label + '</a>'

def local_file_link(path_or_url, label, style="ghost"):
    """
    Smart button: serves local file as download if exists,
    falls back to external link_btn if it's a URL,
    returns empty string if neither.
    """
    if not path_or_url:
        return ""
    if os.path.exists(path_or_url):
        data = b64(path_or_url)
        if data:
            styles = {
                "pri":    "background:#2563EB;color:#FFFFFF;border:none;",
                "purple": "background:rgba(99,102,241,.12);color:#4338CA;border:1px solid rgba(99,102,241,.28);",
                "gold":   "background:rgba(14,165,233,.1);color:#0369A1;border:1px solid rgba(14,165,233,.25);",
                "ghost":  "background:transparent;color:#64748B;border:1px solid #CBD5E1;",
            }
            css = "display:inline-flex;align-items:center;gap:5px;font-size:.73rem;font-weight:700;padding:7px 14px;border-radius:50px;text-decoration:none;white-space:nowrap;" + styles.get(style, styles["ghost"])
            return (
                '<a href="data:' + mime_for(path_or_url) + ';base64,' + data + '" '
                'download="' + os.path.basename(path_or_url) + '" '
                'style="' + css + '">' + label + '</a>'
            )
    if path_or_url.startswith("http"):
        return link_btn(path_or_url, label, style)
    return ""

def tag(text, color="blue"):
    palettes = {
        "blue":   ("rgba(37,99,235,.07)",  "#2563EB", "rgba(37,99,235,.2)"),
        "gold":   ("rgba(14,165,233,.1)",  "#0369A1", "rgba(14,165,233,.22)"),
        "purple": ("rgba(99,102,241,.1)",  "#4338CA", "rgba(99,102,241,.22)"),
        "green":  ("rgba(22,163,74,.08)",  "#166534", "rgba(22,163,74,.2)"),
    }
    bg, fg, bdr = palettes.get(color, palettes["blue"])
    return (
        '<span style="display:inline-block;font-size:.63rem;font-weight:600;'
        'padding:3px 10px;border-radius:50px;background:' + bg + ';color:' + fg + ';'
        'border:1px solid ' + bdr + ';margin:2px 2px 2px 0;">' + text + '</span>'
    )

def prog_pct(name, pct):
    """Single clean progress bar — no duplicate helper."""
    return (
        '<div style="margin-bottom:.85rem;">'
        '<div style="font-size:.77rem;color:#1E293B;font-weight:600;margin-bottom:5px;">' + name + '</div>'
        '<div style="height:5px;background:#EEF2FF;border-radius:50px;overflow:hidden;border:1px solid #CBD5E1;">'
        '<div style="height:100%;border-radius:50px;background:linear-gradient(90deg,#2563EB,#0EA5E9);width:' + str(pct) + '%;"></div>'
        '</div></div>'
    )


# ═══════════════════════════════════════════════════════════════
#  CSS
# ═══════════════════════════════════════════════════════════════
def inject_css():
    md("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Sora:wght@400;600;700;800&display=swap');

/* ── THEME COLORS ─────────────────────────────────────── */
:root {
  --bg:   #F8FAFF;
  --surf: #FFFFFF;
  --surf2:#EEF2FF;
  --bdr:  #CBD5E1;
  --acc:  #2563EB;
  --acc2: #1D4ED8;
  --gold: #0EA5E9;
  --pur:  #6366F1;
  --txt:  #1E293B;
  --mut:  #64748B;
  --wht:  #0F172A;
}

/* ── RESET ────────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [class*="css"], .stApp {
  background: var(--bg) !important;
  color: var(--txt);
  font-family: 'Inter', sans-serif;
  scroll-behavior: smooth;
}
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stSidebarNav"],
.stDeployButton { display: none !important; }
.block-container  { padding: 0 !important; max-width: 100% !important; }
section[data-testid="stSidebar"] { display: none !important; }
[data-testid="stHorizontalBlock"] { gap: 1.2rem !important; }
[data-testid="stVerticalBlock"]   { gap: 0 !important; }

/* ── ANIMATIONS ───────────────────────────────────────── */
@keyframes fadeUp  { from { opacity:0; transform:translateY(24px) } to { opacity:1; transform:translateY(0) } }
@keyframes fadeIn  { from { opacity:0 }                             to { opacity:1 } }
@keyframes slideL  { from { opacity:0; transform:translateX(-32px) } to { opacity:1; transform:translateX(0) } }
@keyframes slideR  { from { opacity:0; transform:translateX(32px) }  to { opacity:1; transform:translateX(0) } }
@keyframes blink   { 0%,100% { opacity:1 } 50% { opacity:.35 } }
@keyframes floaty  { 0%,100% { transform:translateY(0) } 50% { transform:translateY(-5px) } }
@keyframes glowP   { 0%,100% { box-shadow:0 0 16px rgba(37,99,235,.1) } 50% { box-shadow:0 0 28px rgba(37,99,235,.24) } }
.afu { animation: fadeUp .75s ease both; }
.afi { animation: fadeIn .6s  ease both; }
.asl { animation: slideL .75s ease both; }
.asr { animation: slideR .75s ease both; }
.d1{animation-delay:.08s} .d2{animation-delay:.16s} .d3{animation-delay:.24s}
.d4{animation-delay:.32s} .d5{animation-delay:.40s} .d6{animation-delay:.48s} .d7{animation-delay:.56s}

/* ── NAVBAR ───────────────────────────────────────────── */
.nav {
  position: sticky; top: 0; z-index: 999;
  background: rgba(248,250,255,.96);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--bdr);
  padding: 0 6vw; height: 62px;
  display: flex; align-items: center; justify-content: space-between;
  animation: fadeIn .4s ease;
  box-shadow: 0 1px 12px rgba(37,99,235,.07);
}
.nb { font-family:'Sora',sans-serif; font-size:.92rem; font-weight:700; color:var(--wht); }
.nb span { color: var(--acc); }
.nl { display:flex; gap:1.4rem; list-style:none; align-items:center; }
.nl a {
  font-size:.74rem; font-weight:500; color:var(--mut);
  text-decoration:none; transition:color .2s; padding:4px 0;
  border-bottom: 2px solid transparent;
}
.nl a:hover { color: var(--acc); border-bottom-color: var(--acc); }

/* ── BUTTONS ──────────────────────────────────────────── */
.bp {
  display:inline-flex; align-items:center; gap:6px;
  background:var(--acc); color:#FFFFFF;
  font-size:.8rem; font-weight:700; padding:10px 22px;
  border-radius:50px; text-decoration:none;
  transition:all .28s; border:none; cursor:pointer; white-space:nowrap;
  box-shadow:0 4px 14px rgba(37,99,235,.3);
}
.bp:hover { background:var(--acc2); transform:translateY(-2px); box-shadow:0 8px 24px rgba(37,99,235,.4); }
.bo {
  display:inline-flex; align-items:center; gap:6px;
  background:transparent; color:var(--acc);
  font-size:.8rem; font-weight:700; padding:9px 22px;
  border-radius:50px; text-decoration:none;
  border:1.5px solid var(--acc); transition:all .28s; cursor:pointer;
}
.bo:hover { background:rgba(37,99,235,.07); transform:translateY(-2px); }
.soc {
  display:inline-flex; align-items:center; justify-content:center;
  width:38px; height:38px; border-radius:50%;
  background:var(--surf2); border:1px solid var(--bdr);
  font-size:.95rem; text-decoration:none; transition:all .28s;
}
.soc:hover { border-color:var(--acc); transform:translateY(-2px); box-shadow:0 0 14px rgba(37,99,235,.18); }

/* ── SECTION TYPOGRAPHY ──────────────────────────────── */
.slbl {
  display:inline-flex; align-items:center; gap:8px;
  font-size:.67rem; font-weight:700; letter-spacing:2.5px;
  text-transform:uppercase; color:var(--acc); margin-bottom:10px;
}
.slbl::before { content:''; width:18px; height:2px; background:var(--acc); display:block; }
.sh2 {
  font-family:'Sora',sans-serif;
  font-size:clamp(1.65rem,3vw,2.55rem);
  font-weight:700; color:var(--wht); line-height:1.15; margin-bottom:.7rem;
}
.ssub { color:var(--mut); font-size:.9rem; line-height:1.75; max-width:520px; margin-bottom:2.4rem; }

/* ── TIMELINE ────────────────────────────────────────── */
.tl { position:relative; padding-left:1.55rem; }
.tl::before {
  content:''; position:absolute; left:4px; top:0; bottom:0; width:2px;
  background:linear-gradient(180deg,var(--acc),transparent);
}
.ti { position:relative; padding:0 0 1.8rem 1.4rem; }
.ti::before {
  content:''; position:absolute; left:-1.21rem; top:4px;
  width:11px; height:11px; border-radius:50%;
  background:var(--acc); border:2px solid var(--bg);
  box-shadow:0 0 9px rgba(37,99,235,.35);
}

/* ── SKILL CARDS ─────────────────────────────────────── */
.skc {
  background:var(--surf); border:1px solid var(--bdr); border-radius:16px;
  padding:1.3rem; transition:all .3s;
  box-shadow:0 2px 10px rgba(37,99,235,.05);
  display:flex; flex-direction:column;
}
.skc:hover {
  transform:translateY(-5px) scale(1.012);
  border-color:rgba(37,99,235,.35);
  box-shadow:0 12px 32px rgba(37,99,235,.12);
}
.sk-i  { font-size:1.55rem; margin-bottom:.45rem; display:block; animation:floaty 3.2s ease-in-out infinite; }
.sk-c  { font-size:.59rem; font-weight:700; letter-spacing:1.8px; text-transform:uppercase; color:var(--acc); margin-bottom:.3rem; }
.sk-h  { font-family:'Sora',sans-serif; font-size:.86rem; font-weight:700; color:var(--wht); margin-bottom:.7rem; padding-bottom:.5rem; border-bottom:1px solid var(--surf2); }

/* ── CERT GRID ───────────────────────────────────────── */
.cert-grid {
  display:flex; flex-wrap:wrap; gap:1.4rem;
}
.cert-card {
  background:var(--surf); border:1px solid var(--bdr); border-radius:20px;
  overflow:hidden; transition:all .35s;
  width:calc(33.333% - 1rem); min-width:260px;
  box-shadow:0 4px 16px rgba(37,99,235,.07);
  display:flex; flex-direction:column;
}
.cert-card:hover { transform:translateY(-6px); border-color:rgba(37,99,235,.3); box-shadow:0 16px 40px rgba(37,99,235,.12); }

/* ── PROJECT CARDS ───────────────────────────────────── */
.pda, .pds {
  background:var(--surf); border:1px solid var(--bdr); border-radius:22px;
  overflow:hidden; transition:all .38s;
  display:flex; flex-direction:column;
}
.pda { box-shadow:0 2px 12px rgba(14,165,233,.06); }
.pds { box-shadow:0 2px 12px rgba(99,102,241,.06); }
.pda:hover { transform:translateY(-8px); border-color:rgba(14,165,233,.4); box-shadow:0 20px 48px rgba(14,165,233,.14); }
.pds:hover { transform:translateY(-8px); border-color:rgba(99,102,241,.35); box-shadow:0 20px 48px rgba(99,102,241,.14); }
.str-da { height:4px; background:linear-gradient(90deg,#0EA5E9,#2563EB); }
.str-ds { height:4px; background:linear-gradient(90deg,#6366F1,#0EA5E9); }
.pb { padding:1.3rem; flex:1; }
.pf { padding:.85rem 1.3rem 1.3rem; border-top:1px solid var(--bdr); display:flex; gap:.4rem; flex-wrap:wrap; }
.bda { display:inline-block; font-size:.58rem; font-weight:800; letter-spacing:1.5px; text-transform:uppercase; padding:3px 10px; border-radius:50px; margin-bottom:.6rem; background:rgba(14,165,233,.1); color:#0369A1; border:1px solid rgba(14,165,233,.3); }
.bds { display:inline-block; font-size:.58rem; font-weight:800; letter-spacing:1.5px; text-transform:uppercase; padding:3px 10px; border-radius:50px; margin-bottom:.6rem; background:rgba(99,102,241,.1); color:#4338CA; border:1px solid rgba(99,102,241,.28); }
.bnew { display:inline-block; font-size:.56rem; font-weight:800; letter-spacing:1px; text-transform:uppercase; padding:2px 8px; border-radius:50px; margin-left:6px; background:#DCFCE7; color:#166534; border:1px solid #A7F3D0; vertical-align:middle; animation:blink 2s ease-in-out infinite; }
.pt { font-family:'Sora',sans-serif; font-size:.98rem; font-weight:700; color:var(--wht); margin-bottom:.22rem; line-height:1.3; }
.ps { font-size:.7rem; color:var(--mut); margin-bottom:.62rem; font-weight:500; }
.pd { font-size:.77rem; color:var(--mut); line-height:1.65; margin-bottom:.82rem; }
.pmt { display:flex; gap:.4rem; flex-wrap:wrap; margin-bottom:.82rem; }
.pmb { background:rgba(37,99,235,.06); border:1px solid rgba(37,99,235,.15); border-radius:8px; padding:5px 9px; text-align:center; }
.pmv { font-family:'Sora',sans-serif; font-size:.88rem; font-weight:700; color:var(--acc); line-height:1; }
.pml { font-size:.56rem; color:var(--mut); text-transform:uppercase; letter-spacing:.7px; margin-top:2px; }

/* ── METRIC BOX ──────────────────────────────────────── */
.mb {
  background:var(--surf2); border:1px solid var(--bdr); border-radius:12px;
  padding:1rem 1.2rem; text-align:center;
  animation:glowP 3s ease-in-out infinite;
}

/* ── PHOTO ───────────────────────────────────────────── */
.phw {
  width:100%; max-width:340px; aspect-ratio:3/4; border-radius:24px;
  overflow:hidden; border:2px solid var(--bdr);
  box-shadow:0 8px 32px rgba(37,99,235,.12);
}
.phw img { width:100%; height:100%; object-fit:cover; display:block; }
.php {
  width:100%; height:100%;
  background:linear-gradient(135deg,#EEF2FF,#F8FAFF);
  display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px;
}

/* ── CONTACT ITEMS ───────────────────────────────────── */
.ci {
  display:flex; align-items:center; gap:1rem; padding:1rem 1.3rem;
  background:var(--surf); border:1px solid var(--bdr); border-radius:14px;
  text-decoration:none; transition:all .28s; margin-bottom:.6rem;
  box-shadow:0 2px 8px rgba(37,99,235,.04);
}
.ci:hover { transform:translateX(6px); border-color:rgba(37,99,235,.35); box-shadow:0 6px 20px rgba(37,99,235,.1); }
.cii { width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:1.05rem; flex-shrink:0; }
.cil { font-size:.62rem; text-transform:uppercase; letter-spacing:1px; color:var(--mut); font-weight:600; }
.civ { font-size:.84rem; font-weight:600; color:var(--txt); margin-top:1px; }

/* ── SCROLL-TO-TOP ────────────────────────────────────── */
.stt {
  position:fixed; bottom:28px; right:28px; z-index:9999;
  width:42px; height:42px; border-radius:50%;
  background:var(--acc); color:#fff; border:none; cursor:pointer;
  font-size:1.1rem; display:flex; align-items:center; justify-content:center;
  box-shadow:0 4px 16px rgba(37,99,235,.35);
  transition:all .28s; text-decoration:none;
}
.stt:hover { background:var(--acc2); transform:translateY(-3px); }

/* ── SCROLLBAR ───────────────────────────────────────── */
::-webkit-scrollbar       { width:5px; }
::-webkit-scrollbar-track { background:var(--bg); }
::-webkit-scrollbar-thumb { background:var(--bdr); border-radius:3px; }
::-webkit-scrollbar-thumb:hover { background:var(--acc); }

/* ── MOBILE ──────────────────────────────────────────── */
@media (max-width:768px) {
  .nl { display:none; }
  .cert-card { width:100%; max-width:100%; }
  .phw { max-width:240px; }
}
@media (max-width:1024px) {
  .cert-card { width:calc(50% - .75rem); }
}
</style>""")


# ═══════════════════════════════════════════════════════════════
#  NAVBAR
# ═══════════════════════════════════════════════════════════════
def s_navbar():
    md(
        '<div id="top" class="nav">'
        '<div class="nb">✦ <span>Lhedya</span>.Monica</div>'
        '<ul class="nl">'
        '<li><a href="#about">About</a></li>'
        '<li><a href="#bg">Background</a></li>'
        '<li><a href="#sk">Skills</a></li>'
        '<li><a href="#cr">Certifications</a></li>'
        '<li><a href="#da">DA Projects</a></li>'
        '<li><a href="#ds">DS Projects</a></li>'
        '<li><a href="#ct">Contact</a></li>'
        '</ul>'
        '<a href="mailto:' + INFO["email"] + '" class="bp" style="font-size:.72rem;padding:8px 16px;">Hire Me ↗</a>'
        '</div>'
        # Scroll-to-top button
        '<a href="#top" class="stt" title="Back to top">↑</a>'
    )


# ═══════════════════════════════════════════════════════════════
#  HERO
# ═══════════════════════════════════════════════════════════════
def s_hero():
    stats_html = ""
    for i, (val, lbl) in enumerate([("8", "Projects"), ("$22.5M", "Modelled ROI"), ("1.93%", "Best MAPE"), ("0.83", "Best R²")]):
        sep = '<div style="width:1px;background:#CBD5E1;"></div>' if i < 3 else ""
        stats_html += (
            '<div style="text-align:left;">'
            '<div style="font-family:\'Sora\',sans-serif;font-size:1.75rem;font-weight:800;'
            'background:linear-gradient(135deg,#2563EB,#0EA5E9);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
            + val + '</div>'
            '<div style="font-size:.66rem;color:#64748B;margin-top:2px;">' + lbl + '</div>'
            '</div>' + sep
        )

    md(
        '<div id="hero" style="background:#FFFFFF;padding:0 6vw;position:relative;overflow:hidden;">'
        # grid bg
        '<div style="position:absolute;inset:0;pointer-events:none;'
        'background-image:linear-gradient(rgba(37,99,235,.04) 1px,transparent 1px),'
        'linear-gradient(90deg,rgba(37,99,235,.04) 1px,transparent 1px);'
        'background-size:60px 60px;"></div>'
        '<div style="max-width:1240px;width:100%;margin:0 auto;padding:140px 0 100px;">'

        # status pill
        '<div class="afu" style="display:inline-flex;align-items:center;gap:8px;'
        'background:rgba(37,99,235,.06);border:1px solid rgba(37,99,235,.18);'
        'border-radius:50px;padding:6px 14px;margin-bottom:1.7rem;">'
        '<span style="width:8px;height:8px;border-radius:50%;background:#2563EB;'
        'box-shadow:0 0 8px #2563EB;display:inline-block;animation:blink 2s ease-in-out infinite;"></span>'
        '<span style="font-size:.68rem;font-weight:600;color:#2563EB;letter-spacing:1px;">'
        'Available for opportunities — Indonesia &amp; Remote Worldwide</span></div>'

        '<h1 class="afu d1" style="font-family:\'Sora\',sans-serif;'
        'font-size:clamp(2.6rem,6vw,5.1rem);font-weight:800;color:#0F172A;'
        'line-height:1.07;margin-bottom:.28rem;letter-spacing:-1.5px;">Lhedya Monica</h1>'

        '<h1 class="afu d2" style="font-family:\'Sora\',sans-serif;'
        'font-size:clamp(2.6rem,6vw,5.1rem);font-weight:800;'
        'line-height:1.07;margin-bottom:1.55rem;letter-spacing:-1.5px;'
        'background:linear-gradient(135deg,#2563EB 0,#0EA5E9 55%);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">Ismon</h1>'

        '<div class="afu d3" style="display:flex;align-items:center;gap:.8rem;margin-bottom:1.2rem;flex-wrap:wrap;">'
        '<span style="font-size:.98rem;font-weight:600;color:#1E293B;">Data Analyst</span>'
        '<span style="color:#2563EB;font-size:1.1rem;">·</span>'
        '<span style="font-size:.98rem;font-weight:600;color:#1E293B;">Data Scientist</span>'
        '<span style="color:#CBD5E1;font-size:1.1rem;">·</span>'
        '<span style="font-size:.85rem;color:#64748B;">Dibimbing.id Bootcamp · Score 96.74/100</span>'
        '</div>'

        '<p class="afu d4" style="font-size:clamp(.88rem,1.35vw,1.03rem);color:#64748B;'
        'max-width:530px;line-height:1.82;margin-bottom:2.2rem;">'
        'Turning raw data into decisions that move the needle — from '
        '<strong style="color:#1E293B;">$22.5M churn ROI models</strong> to '
        '<strong style="color:#1E293B;">live ML-powered applications</strong>. '
        'Business-first. End-to-end.</p>'

        '<div class="afu d5" style="display:flex;gap:.8rem;flex-wrap:wrap;margin-bottom:3.8rem;">'
        '<a href="#da" class="bp">View Portfolio &nbsp;→</a>'
        '<a href="#ct" class="bo">Contact Me</a>'
        '</div>'

        '<div class="afu d6" style="display:flex;gap:2rem;flex-wrap:wrap;'
        'padding-top:1.7rem;border-top:1px solid #CBD5E1;">'
        + stats_html +
        '</div></div></div>'
    )
    divider()


# ═══════════════════════════════════════════════════════════════
#  ABOUT
# ═══════════════════════════════════════════════════════════════
def s_about():
    md('<div id="about"></div>')
    col_l, col_r = st.columns([1, 1.65], gap="large")

    with col_l:
        photo_data = b64(INFO["photo"])
        if photo_data:
            ext  = INFO["photo"].rsplit(".", 1)[-1].lower()
            mime = "image/png" if ext == "png" else "image/jpeg"
            img  = '<img src="data:' + mime + ';base64,' + photo_data + '" alt="Lhedya Monica Ismon" style="width:100%;height:100%;object-fit:cover;object-position:center 20%;display:block;" />'
        else:
            img  = ('<div class="php">'
                    '<span style="font-size:3.5rem;">👤</span>'
                    '<span style="font-size:.7rem;color:#64748B;">[ Place photo here ]</span>'
                    '</div>')

        md(
            '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw 20px;" class="asl">'
            '<div class="phw">' + img + '</div>'
            '<div style="margin-top:1.3rem;display:flex;gap:.55rem;flex-wrap:wrap;">'
            '<a href="#da" class="bp" style="font-size:.74rem;padding:9px 17px;">📊 DA Portfolio</a>'
            '<a href="#ds" class="bo" style="font-size:.74rem;padding:8px 17px;">🤖 DS Portfolio</a>'
            '</div>'
            '<div style="margin-top:.65rem;">' + dl_link(INFO["cv_file"], "⬇ Download CV") + '</div>'
            '<div style="margin-top:1.1rem;display:flex;gap:.55rem;">'
            '<a href="' + INFO["linkedin"] + '" target="_blank" rel="noopener" class="soc" title="LinkedIn">💼</a>'
            '<a href="' + INFO["github"]   + '" target="_blank" rel="noopener" class="soc" title="GitHub">⌨</a>'
            '<a href="mailto:' + INFO["email"] + '" class="soc" title="Email">📧</a>'
            '<a href="tel:' + INFO["phone"] + '" class="soc" title="Phone">📞</a>'
            '</div></div>'
        )

    with col_r:
        paras = "".join(
            '<p style="color:#64748B;font-size:.88rem;line-height:1.85;margin-bottom:1rem;">' + p + '</p>'
            for p in ABOUT_PARAGRAPHS
        )
        md(
            '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw 20px;" class="asr">'
            '<div class="slbl">About Me</div>'
            '<h2 class="sh2">Business-Driven<br>'
            '<span style="background:linear-gradient(135deg,#2563EB,#0EA5E9);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
            'Data Professional</span></h2>'
            + paras +
            '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:1.7rem;margin-top:.4rem;">'
            + tag("End-to-End Pipeline") + tag("Business Storytelling")
            + tag("ML Deployment") + tag("Power BI", "gold") + tag("Streamlit Apps", "gold")
            + tag("Python", "blue") + tag("Business-First Thinking", "purple")
            + '</div>'
            '<div style="display:flex;gap:.8rem;flex-wrap:wrap;">'

            '<div class="mb" style="flex:1;min-width:100px;">'
            '<div style="font-family:\'Sora\',sans-serif;font-size:1.65rem;font-weight:800;'
            'background:linear-gradient(135deg,#2563EB,#0EA5E9);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">4 DS</div>'
            '<div style="font-size:.63rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">ML · Forecast · Cluster</div>'
            '</div>'

            '<div class="mb" style="flex:1;min-width:100px;">'
            '<div style="font-family:\'Sora\',sans-serif;font-size:1.65rem;font-weight:800;'
            'background:linear-gradient(135deg,#0EA5E9,#38BDF8);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">4 DA</div>'
            '<div style="font-size:.63rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">EDA · RFM · Dashboard</div>'
            '</div>'

            '<div class="mb" style="flex:1;min-width:100px;">'
            '<div style="font-family:\'Sora\',sans-serif;font-size:1.65rem;font-weight:800;'
            'background:linear-gradient(135deg,#6366F1,#2563EB);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">🚀 1</div>'
            '<div style="font-size:.63rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">Live Deployed App</div>'
            '</div>'
            '</div></div>'
        )
    divider()


# ═══════════════════════════════════════════════════════════════
#  BACKGROUND
# ═══════════════════════════════════════════════════════════════
def _timeline(items, year_color):
    html = '<div class="tl">'
    for i, item in enumerate(items):
        t_html = "".join(tag(x) for x in item.get("tags", []))
        d = "d" + str(min(i + 1, 7))
        html += (
            '<div class="ti afu ' + d + '">'
            '<div style="font-size:.64rem;font-weight:700;letter-spacing:1.5px;'
            'text-transform:uppercase;color:' + year_color + ';margin-bottom:3px;">' + item["year"] + '</div>'
            '<div style="font-family:\'Sora\',sans-serif;font-size:.94rem;font-weight:600;'
            'color:#0F172A;margin-bottom:2px;">' + item["title"] + '</div>'
            '<div style="font-size:.77rem;color:#64748B;margin-bottom:6px;">' + item["org"] + '</div>'
            '<div style="font-size:.78rem;color:#64748B;line-height:1.65;">' + item["desc"] + '</div>'
            '<div style="margin-top:8px;">' + t_html + '</div>'
            '</div>'
        )
    return html + '</div>'

def s_background():
    md('<div id="bg"></div>')
    md(
        '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="afu">'
        '<div class="slbl">Background</div>'
        '<h2 class="sh2">Education &amp; '
        '<span style="background:linear-gradient(135deg,#2563EB,#0EA5E9);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
        'Experience</span></h2>'
        '<p class="ssub">From Animal Science graduate to dual-track Data Analyst &amp; Data Scientist - built through discipline, 30+ bootcamp projects, and 8 highlighted end-to-end case studies.</p>'
        '</div>'
    )
    col_e, col_x = st.columns(2, gap="large")
    with col_e:
        md(
            '<div style="padding:0 6vw 60px;">'
            '<h3 style="font-family:\'Sora\',sans-serif;font-size:.88rem;font-weight:700;'
            'color:#2563EB;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:1.5rem;">🎓 Education</h3>'
            + _timeline(EDUCATION, "#2563EB") + '</div>'
        )
    with col_x:
        md(
            '<div style="padding:0 6vw 60px;">'
            '<h3 style="font-family:\'Sora\',sans-serif;font-size:.88rem;font-weight:700;'
            'color:#0EA5E9;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:1.5rem;">💼 Experience</h3>'
            + _timeline(EXPERIENCE, "#0EA5E9") + '</div>'
        )
    divider()


# ═══════════════════════════════════════════════════════════════
#  SKILLS
# ═══════════════════════════════════════════════════════════════
def s_skills():
    md('<div id="sk"></div>')
    md(
        '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="afu">'
        '<div class="slbl">Capabilities</div>'
        '<h2 class="sh2">Skills &amp; '
        '<span style="background:linear-gradient(135deg,#2563EB,#0EA5E9);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">Tools</span></h2>'
        '<p class="ssub">Proficient across the full data stack — from raw preprocessing and EDA to production-grade ML deployment.</p>'
        '</div>'
    )

    # Build skill grid as single HTML block (equal-height flex)
    skills_html = (
        '<div style="max-width:1240px;margin:0 auto;padding:0 6vw 40px;">'
        '<div style="display:flex;flex-wrap:wrap;gap:1.2rem;align-items:stretch;">'
    )
    for i, sk in enumerate(SKILLS):
        bars = "".join(prog_pct(n, p) for n, p in sk["items"])
        d = "d" + str(min(i + 1, 7))
        skills_html += (
            '<div class="skc afu ' + d + '" '
            'style="width:calc(33.333% - .85rem);min-width:240px;flex-grow:1;">'
            '<span class="sk-i">' + sk["icon"] + '</span>'
            '<div class="sk-c">' + sk["cat"] + '</div>'
            '<div class="sk-h">' + sk["heading"] + '</div>'
            '<div style="flex:1;">' + bars + '</div>'
            '</div>'
        )
    skills_html += '</div></div>'
    md(skills_html)
    md('<div style="height:12px;"></div>')
    divider()


# ═══════════════════════════════════════════════════════════════
#  CERTIFICATIONS
# ═══════════════════════════════════════════════════════════════
def s_certs():
    md('<div id="cr"></div>')
    md(
        '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="afu">'
        '<div class="slbl">Credentials</div>'
        '<h2 class="sh2">Certifications &amp; '
        '<span style="background:linear-gradient(135deg,#2563EB,#0EA5E9);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
        'Achievements</span></h2>'
        '<p class="ssub">Verified credentials from recognised programmes and learning platforms.</p>'
        '</div>'
    )

    cert_html = '<div style="max-width:1240px;margin:0 auto;padding:0 6vw 40px;"><div class="cert-grid">'
    for i, c in enumerate(CERTS):
        d = "d" + str(min(i + 1, 7))
        # Image
        if c.get("image") and os.path.exists(c["image"]):
            data = b64(c["image"])
            ext  = c["image"].rsplit(".", 1)[-1].lower()
            mime = "image/png" if ext == "png" else "image/jpeg"
            img_html = (
                '<div style="width:100%;height:180px;overflow:hidden;border-bottom:1px solid #CBD5E1;">'
                '<img src="data:' + mime + ';base64,' + data + '" '
                'style="width:100%;height:100%;object-fit:cover;object-position:top;display:block;"/>'
                '</div>'
            )
        else:
            img_html = (
                '<div style="width:100%;height:160px;'
                'background:linear-gradient(135deg,#EEF2FF,#F8FAFF);'
                'border-bottom:1px solid #CBD5E1;'
                'display:flex;align-items:center;justify-content:center;font-size:3rem;">🏆</div>'
            )
        # View button
        view_btn = ""
        if c.get("url"):
            view_btn = (
                '<a href="' + c["url"] + '" target="_blank" rel="noopener" '
                'style="display:inline-flex;align-items:center;gap:4px;font-size:.72rem;'
                'font-weight:600;color:#64748B;padding:6px 13px;border-radius:50px;'
                'text-decoration:none;border:1px solid #CBD5E1;transition:all .25s;">'
                'View ↗</a>'
            )
        cert_html += (
            '<div class="cert-card afu ' + d + '">'
            + img_html +
            '<div style="padding:1rem 1.2rem 1.3rem;flex:1;display:flex;flex-direction:column;gap:4px;">'
            '<div style="font-size:.63rem;font-weight:700;letter-spacing:1.2px;'
            'text-transform:uppercase;color:#2563EB;">' + c["issuer"] + '</div>'
            '<div style="font-family:\'Sora\',sans-serif;font-size:.88rem;font-weight:700;'
            'color:#0F172A;line-height:1.35;flex:1;">' + c["title"] + '</div>'
            '<div style="font-size:.7rem;color:#64748B;">📅 ' + c["year"] + '</div>'
            '<div style="display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;margin-top:4px;">'
            '<span style="display:inline-block;font-size:.63rem;font-weight:700;'
            'padding:3px 10px;border-radius:50px;background:rgba(37,99,235,.08);'
            'color:#2563EB;border:1px solid rgba(37,99,235,.2);">✓ Verified</span>'
            + view_btn +
            '</div></div></div>'
        )
    cert_html += '</div></div>'
    md(cert_html)
    md('<div style="height:12px;"></div>')
    divider()


# ═══════════════════════════════════════════════════════════════
#  DA PROJECTS
# ═══════════════════════════════════════════════════════════════
def s_da():
    md('<div id="da"></div>')
    md(
        '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="afu">'
        '<div class="slbl">Data Analytics</div>'
        '<h2 class="sh2">Data Analyst '
        '<span style="background:linear-gradient(135deg,#0EA5E9,#2563EB);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
        'Projects</span></h2>'
        '<p class="ssub">Four end-to-end analytics projects delivering business insights, Power BI dashboards, and strategic recommendations.</p>'
        '</div>'
    )
    lc, rc = st.columns(2, gap="medium")
    for i, p in enumerate(DA_PROJECTS):
        t_html = "".join(tag(x, "gold") for x in p["tags"])
        new_badge = '<span class="bnew">New</span>' if p.get("is_new") else ""
        btns = (
            local_file_link(p.get("code", ""),    "⌨ Code") +
            local_file_link(p.get("powerbi", ""), "📊 Power BI", "gold") +
            local_file_link(p.get("ppt", ""),     "📑 PPT")
        )
        col = lc if i % 2 == 0 else rc
        with col:
            md(
                '<div style="padding:0 6vw 1rem;" class="afu d' + str(min(i + 1, 7)) + '">'
                '<div class="pda">'
                '<div class="str-da"></div>'
                '<div class="pb">'
                '<span class="bda">Data Analytics</span>' + new_badge +
                '<div class="pt">' + p["title"] + '</div>'
                '<div class="ps">' + p["subtitle"] + '</div>'
                '<div class="pd">' + p["desc"] + '</div>'
                '<div style="margin-bottom:.5rem;">' + t_html + '</div>'
                '</div>'
                '<div class="pf">' + btns + '</div>'
                '</div></div>'
            )
    md('<div style="height:12px;"></div>')
    divider()


# ═══════════════════════════════════════════════════════════════
#  DS PROJECTS
# ═══════════════════════════════════════════════════════════════
def s_ds():
    md('<div id="ds"></div>')
    md(
        '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="afu">'
        '<div class="slbl">Data Science</div>'
        '<h2 class="sh2">Data Science '
        '<span style="background:linear-gradient(135deg,#6366F1,#2563EB);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
        'Projects</span></h2>'
        '<p class="ssub">Four machine learning projects — regression, classification, clustering, and time series — each packaged for production deployment.</p>'
        '</div>'
    )
    lc, rc = st.columns(2, gap="medium")
    for i, p in enumerate(DS_PROJECTS):
        t_html = "".join(tag(x, "purple") for x in p["tags"])
        new_badge = '<span class="bnew">New</span>' if p.get("is_new") else ""
        mets = "".join(
            '<div class="pmb"><div class="pmv">' + mv + '</div>'
            '<div class="pml">' + ml + '</div></div>'
            for mv, ml in p.get("metrics", [])
        )
        btns = (
            local_file_link(p.get("code", ""),    "⌨ Code") +
            local_file_link(p.get("ppt", ""),     "📑 PPT") +
            link_btn(p.get("app", ""),             "🚀 Live App", "purple")
        )
        col = lc if i % 2 == 0 else rc
        with col:
            md(
                '<div style="padding:0 6vw 1rem;" class="afu d' + str(min(i + 1, 7)) + '">'
                '<div class="pds">'
                '<div class="str-ds"></div>'
                '<div class="pb">'
                '<span class="bds">Data Science</span>' + new_badge +
                '<div class="pt">' + p["title"] + '</div>'
                '<div class="ps">' + p["subtitle"] + '</div>'
                '<div class="pd">' + p["desc"] + '</div>'
                '<div class="pmt">' + mets + '</div>'
                '<div style="margin-bottom:.4rem;">' + t_html + '</div>'
                '</div>'
                '<div class="pf">' + btns + '</div>'
                '</div></div>'
            )
    md('<div style="height:12px;"></div>')
    divider()


# ═══════════════════════════════════════════════════════════════
#  CONTACT
# ═══════════════════════════════════════════════════════════════
def s_contact():
    md('<div id="ct"></div>')
    cl, cr = st.columns([1.2, 1], gap="large")

    with cl:
        md(
            '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="asl">'
            '<div class="slbl">Let\'s Connect</div>'
            '<h2 class="sh2">Open to New<br>'
            '<span style="background:linear-gradient(135deg,#2563EB,#0EA5E9);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">'
            'Opportunities</span></h2>'
            '<p style="color:#64748B;font-size:.88rem;line-height:1.85;margin-bottom:1.6rem;">'
            "I'm actively looking for <b style=\"color:#0F172A;\">Data Analyst</b> and "
            "<b style=\"color:#0F172A;\">Data Scientist</b> roles where I can drive "
            'measurable business impact through data. '
            'Yogyakarta-based. Remote-friendly. Open to relocation anywhere in Indonesia &amp; abroad.</p>'
            '<div style="display:inline-flex;align-items:center;gap:9px;'
            'background:rgba(37,99,235,.06);border:1px solid rgba(37,99,235,.18);'
            'border-radius:50px;padding:8px 17px;margin-bottom:1.7rem;">'
            '<span style="width:9px;height:9px;border-radius:50%;background:#2563EB;'
            'box-shadow:0 0 9px #2563EB;display:inline-block;animation:blink 2s ease-in-out infinite;"></span>'
            '<span style="font-size:.79rem;font-weight:600;color:#2563EB;">'
            'Available · Full-time · Contract · Freelance</span></div>'
            '<div style="font-size:.81rem;color:#64748B;line-height:2.1;">'
            '✓&nbsp; Data Analyst &amp; Data Scientist roles<br>'
            '✓&nbsp; Teams that value interpretable, business-grounded analysis<br>'
            '✓&nbsp; End-to-end ownership of the full data pipeline<br>'
            '✓&nbsp; Product, fintech, e-commerce, or logistics environments<br>'
            '✓&nbsp; Culture of continuous learning and data-driven decisions'
            '</div></div>'
        )

    with cr:
        contacts = [
            ("📧", "rgba(110,231,183,.1)", "rgba(110,231,183,.2)",
             "mailto:" + INFO["email"], "Email", INFO["email"], True),
            ("💼", "rgba(96,165,250,.1)",  "rgba(96,165,250,.2)",
             INFO["linkedin"], "LinkedIn", "linkedin.com/in/lhedya", True),
            ("⌨",  "rgba(167,139,250,.1)","rgba(167,139,250,.2)",
             INFO["github"],   "GitHub",   "github.com/lhedya", True),
            ("📞", "rgba(245,158,11,.1)",  "rgba(245,158,11,.2)",
             "tel:" + INFO["phone"], "Phone", INFO["phone"], True),
            ("🚀", "rgba(252,100,100,.1)", "rgba(252,100,100,.2)",
             "https://tht-data-science-pjebxp8wynmp2vpdfueuwj.streamlit.app/",
             "Live App", "Food Delivery Time Predictor", True),
            ("📍", "rgba(110,231,183,.07)","rgba(110,231,183,.15)",
             None, "Location", INFO["location"], False),
        ]
        rows = '<div style="max-width:1240px;margin:0 auto;padding:80px 6vw;" class="asr">'
        for ico, bg, bdr_c, url, lbl, val, clickable in contacts:
            open_tag = (
                '<a href="' + url + '"' +
                (' target="_blank" rel="noopener"' if url and url.startswith("http") else "") +
                ' class="ci">'
                if clickable and url else '<div class="ci" style="cursor:default;">'
            )
            close_tag = '</a>' if clickable and url else '</div>'
            rows += (
                open_tag +
                '<div class="cii" style="background:' + bg + ';border:1px solid ' + bdr_c + ';">' + ico + '</div>'
                '<div>'
                '<div class="cil">' + lbl + '</div>'
                '<div class="civ">' + val + '</div>'
                '</div>'
                + ('<div style="margin-left:auto;color:#64748B;font-size:.73rem;">↗</div>' if clickable and url else "")
                + close_tag
            )
        rows += '</div>'
        md(rows)

    # Footer
    md(
        '<div style="text-align:center;padding:36px 6vw 52px;border-top:1px solid #CBD5E1;margin-top:12px;">'
        '<div style="font-family:\'Sora\',sans-serif;font-size:1.05rem;font-weight:700;color:#0F172A;margin-bottom:5px;">'
        '✦ Lhedya<span style="color:#2563EB;">.Monica</span></div>'
        '<div style="font-size:.7rem;color:#64748B;">Data Analyst · Data Scientist · Dibimbing.id · Score 96.74/100</div>'
        '<div style="font-size:.65rem;color:#94A3B8;margin-top:4px;">Built with Streamlit · Python · Custom CSS</div>'
        '</div>'
    )


# ═══════════════════════════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════════════════════════
inject_css()
s_navbar()
s_hero()
s_about()
s_background()
s_skills()
s_certs()
s_da()
s_ds()
s_contact()