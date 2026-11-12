import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import base64
from pathlib import Path

# ---------------------------------------------------------
# Page Configuration & Viewport Meta
# ---------------------------------------------------------
LOGO_PATH = Path("assets/logo.png")
if not LOGO_PATH.exists():
    LOGO_PATH = Path("logo.png")

def get_base64_image(image_path):
    if image_path.exists():
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

logo_b64 = get_base64_image(LOGO_PATH)

st.set_page_config(
    page_title="EduPulse | Student Performance Analytics",
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Responsive Custom CSS & Design System
# ---------------------------------------------------------
st.markdown("""
<style>
    /* Google Font Import */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main Container Padding & Responsiveness */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: clamp(1rem, 3.5vw, 2.5rem) !important;
        padding-right: clamp(1rem, 3.5vw, 2.5rem) !important;
        max-width: 1440px !important;
    }

    /* Hero Banner Header */
    .dashboard-header {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 40%, #4338ca 100%);
        border-radius: 16px;
        padding: clamp(1.2rem, 3vw, 2rem);
        color: #ffffff;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px -5px rgba(67, 56, 202, 0.25);
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 1.2rem;
    }

    .dashboard-header-brand {
        display: flex;
        align-items: center;
        gap: clamp(0.9rem, 2vw, 1.35rem);
    }

    .dashboard-logo {
        width: clamp(60px, 6vw, 76px);
        height: auto;
        border-radius: 18px;
        box-shadow: 0 10px 25px -4px rgba(0, 0, 0, 0.4), 0 0 20px rgba(99, 102, 241, 0.35);
        border: 1.5px solid rgba(255, 255, 255, 0.25);
        background: rgba(255, 255, 255, 0.05);
        padding: 3px;
        flex-shrink: 0;
        transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.3s ease;
    }

    .dashboard-logo:hover {
        transform: scale(1.08) translateY(-2px);
        box-shadow: 0 16px 36px -4px rgba(0, 0, 0, 0.5), 0 0 30px rgba(99, 102, 241, 0.55);
    }

    .dashboard-header-text h1 {
        color: #ffffff !important;
        font-size: clamp(1.35rem, 2.8vw, 2.2rem) !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em;
        margin: 0 0 0.35rem 0 !important;
        line-height: 1.25;
    }

    .dashboard-header-text p {
        color: #c7d2fe !important;
        font-size: clamp(0.85rem, 1.4vw, 1.02rem) !important;
        margin: 0 !important;
        font-weight: 400;
        max-width: 650px;
        line-height: 1.5;
    }

    .header-badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
    }

    .header-badge {
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.22);
        padding: 0.45rem 0.9rem;
        border-radius: 9999px;
        font-size: clamp(0.75rem, 1.1vw, 0.85rem);
        font-weight: 600;
        color: #f8fafc;
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
    }

    /* Metric Cards Grid */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .metric-card {
        background: var(--secondary-background-color, #ffffff);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 14px;
        padding: 1.2rem 1.4rem;
        box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
        position: relative;
        overflow: hidden;
        min-width: 0;
    }

    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 24px -4px rgba(67, 56, 202, 0.12);
        border-color: rgba(99, 102, 241, 0.4);
    }

    .metric-card::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3.5px;
        background: var(--card-accent, linear-gradient(90deg, #6366f1, #8b5cf6));
    }

    .metric-title {
        font-size: 0.82rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.75;
        margin-bottom: 0.45rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .metric-value {
        font-size: clamp(1.5rem, 2.4vw, 2.1rem);
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.15;
        margin-bottom: 0.35rem;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .metric-sub {
        font-size: 0.8rem;
        opacity: 0.75;
        font-weight: 500;
        display: flex;
        align-items: center;
        gap: 0.3rem;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    /* Section & Chart Headers */
    .section-title {
        font-size: 1.25rem;
        font-weight: 700;
        letter-spacing: -0.01em;
        margin-top: 0.5rem;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .chart-container-card {
        background: var(--secondary-background-color, #ffffff);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 14px;
        padding: 1.2rem;
        box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.04);
        margin-bottom: 1.25rem;
        transition: border-color 0.2s ease;
    }

    .chart-title {
        font-size: 1.02rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .chart-subtitle {
        font-size: 0.8rem;
        opacity: 0.7;
        margin-bottom: 0.85rem;
        line-height: 1.4;
    }

    /* Student Profile Card */
    .student-badge-card {
        background: var(--secondary-background-color, #ffffff);
        border: 1px solid rgba(128, 128, 128, 0.18);
        border-radius: 14px;
        padding: 1.3rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.04);
    }

    /* Responsive Media Queries */
    @media (max-width: 992px) {
        .metric-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    @media (max-width: 768px) {
        .block-container {
            padding-top: 1rem !important;
            padding-left: 0.75rem !important;
            padding-right: 0.75rem !important;
        }

        .metric-grid {
            grid-template-columns: 1fr 1fr;
            gap: 0.75rem;
        }

        .metric-card {
            padding: 1rem;
        }

        .metric-value {
            font-size: 1.35rem;
        }

        .dashboard-header {
            flex-direction: column;
            align-items: flex-start;
            padding: 1.2rem;
        }
    }

    @media (max-width: 520px) {
        .metric-grid {
            grid-template-columns: 1fr;
        }
        
        .header-badge-container {
            width: 100%;
        }
        
        .header-badge {
            width: 100%;
            justify-content: center;
        }
    }

    /* Streamlit Tab Enhancements */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 2px solid rgba(128, 128, 128, 0.15);
        padding-bottom: 4px;
        margin-bottom: 1.2rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        font-weight: 600;
        font-size: clamp(0.85rem, 1.2vw, 0.95rem);
        padding: 0.55rem 1.1rem;
    }

    /* Sidebar Styling */
    div[data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.15);
    }

    .sidebar-brand-card {
        display: flex;
        align-items: center;
        gap: 0.85rem;
        padding: 0.4rem 0.2rem 1rem 0.2rem;
        margin-bottom: 0.8rem;
        border-bottom: 1px solid rgba(128, 128, 128, 0.15);
    }

    .sidebar-logo {
        width: 42px;
        height: auto;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
        flex-shrink: 0;
    }

    .sidebar-kpi-pill {
        background: rgba(79, 70, 229, 0.08);
        border: 1px solid rgba(79, 70, 229, 0.2);
        padding: 0.6rem 0.8rem;
        border-radius: 10px;
        margin-top: 0.75rem;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Data Loading & Enrichment
# ---------------------------------------------------------
SUBJECT_COLUMNS = ["Math", "Science", "English", "Social Studies", "Language"]

@st.cache_data
def load_data():
    data = pd.read_csv("student_marks.csv").rename(columns={
        "student_name": "Name",
        "maths_marks": "Math",
        "science_marks": "Science",
        "english_marks": "English",
        "social_studies_marks": "Social Studies",
        "language_marks": "Language",
    })
    
    # Calculate Average & Totals
    data["Average"] = data[SUBJECT_COLUMNS].mean(axis=1).round(1)
    data["Total Marks"] = data[SUBJECT_COLUMNS].sum(axis=1)

    # Assign Performance Category & Grade
    def assign_grade(score):
        if score >= 90:
            return "A+ (Outstanding)"
        elif score >= 80:
            return "A (Excellent)"
        elif score >= 70:
            return "B (Good)"
        elif score >= 60:
            return "C (Average)"
        else:
            return "Needs Support"

    data["Grade"] = data["Average"].apply(assign_grade)

    # Attendance Status
    def attendance_status(pct):
        if pct >= 90:
            return "Excellent (≥90%)"
        elif pct >= 75:
            return "Good (75-89%)"
        else:
            return "At Risk (<75%)"

    data["Attendance Status"] = data["Attendance"].apply(attendance_status)
    return data

df_raw = load_data()

# ---------------------------------------------------------
# Sidebar - Responsive Control Panel
# ---------------------------------------------------------
with st.sidebar:
    if logo_b64:
        st.markdown(f"""
        <div class="sidebar-brand-card">
            <img src="data:image/png;base64,{logo_b64}" class="sidebar-logo" alt="EduPulse Logo" />
            <div>
                <div style="font-weight: 800; font-size: 1.12rem; line-height: 1.15; color: var(--text-color, #1e1b4b);">EduPulse</div>
                <div style="font-size: 0.74rem; opacity: 0.7; font-weight: 500;">Performance Suite</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🎛️ Dashboard Controls")
    st.caption("Filter students and customize analytical views")

    # Search Filter
    search_query = st.text_input(
        "🔍 Search Student",
        placeholder="Type a student name...",
        help="Search for a student by their full or partial name"
    ).strip()

    # Department Filter
    all_depts = sorted(df_raw["Department"].unique().tolist())
    selected_depts = st.multiselect(
        "🏢 Department",
        options=all_depts,
        default=all_depts,
        help="Select one or more departments to include"
    )

    # Attendance Range Slider
    min_att = int(df_raw["Attendance"].min())
    att_range = st.slider(
        "📅 Attendance Range (%)",
        min_value=0,
        max_value=100,
        value=(max(0, min_att - 5), 100),
        step=1,
        help="Filter students falling within the attendance percentage window"
    )

    # Minimum Marks Slider
    marks_threshold = st.slider(
        "🎯 Minimum Average Marks",
        min_value=0,
        max_value=100,
        value=0,
        step=5,
        help="Filter students whose average mark is above or equal to this threshold"
    )

    chart_student_limit = st.slider(
        "📊 Students shown in charts",
        min_value=5,
        max_value=25,
        value=12,
        step=1,
        help="Limit student-level charts to keep them readable"
    )

    st.markdown("---")
    
    # Active Filter Summary Pill
    st.markdown("#### 📌 Live Filter Summary")
    st.markdown(f"""
    <div class="sidebar-kpi-pill">
        <div><strong>Cohort Size:</strong> {len(df_raw)} students</div>
        <div><strong>Threshold:</strong> Avg ≥ {marks_threshold} marks</div>
        <div><strong>Attendance:</strong> {att_range[0]}% – {att_range[1]}%</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# Filter Application
# ---------------------------------------------------------
filtered_df = df_raw[
    (df_raw["Department"].isin(selected_depts)) &
    (df_raw["Attendance"].between(att_range[0], att_range[1])) &
    (df_raw["Average"] >= marks_threshold)
]

if search_query:
    filtered_df = filtered_df[
        filtered_df["Name"].str.contains(search_query, case=False, na=False)
    ]

# ---------------------------------------------------------
# Hero Banner
# ---------------------------------------------------------
cohort_pct = (len(filtered_df) / len(df_raw) * 100) if len(df_raw) > 0 else 0
logo_html = f'<img src="data:image/png;base64,{logo_b64}" class="dashboard-logo" alt="Logo" />' if logo_b64 else '<span style="font-size:2.2rem;">📊</span>'

st.markdown(f"""
<div class="dashboard-header">
    <div class="dashboard-header-brand">
        {logo_html}
        <div class="dashboard-header-text">
            <h1>Student Performance Dashboard</h1>
            <p>Comprehensive academic analytics, attendance tracking, and individual progress insights with interactive exploration.</p>
        </div>
    </div>
    <div class="header-badge-container">
        <div class="header-badge"><span>👥</span> Filtered: {len(filtered_df)} of {len(df_raw)} ({cohort_pct:.0f}%)</div>
        <div class="header-badge"><span>🏢</span> {len(selected_depts)} Department(s) Selected</div>
        <div class="header-badge"><span>🎯</span> Benchmark: ≥ 75% Attendance</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Empty State Warning
if filtered_df.empty:
    st.warning("⚠️ No students match the active filter criteria. Try expanding your department selection or lowering the score threshold in the sidebar.")
    st.stop()

# ---------------------------------------------------------
# Top KPI Metric Cards (Responsive Grid)
# ---------------------------------------------------------
total_students = len(filtered_df)
avg_marks = filtered_df["Average"].mean()
avg_attendance = filtered_df["Attendance"].mean()
top_student_row = filtered_df.loc[filtered_df["Average"].idxmax()]
at_risk_count = len(filtered_df[filtered_df["Attendance"] < 75])

st.markdown(f"""
<div class="metric-grid">
    <div class="metric-card" style="--card-accent: linear-gradient(90deg, #4f46e5, #6366f1);">
        <div class="metric-title">
            <span>Enrolled Cohort</span>
            <span>👥</span>
        </div>
        <div class="metric-value">{total_students}</div>
        <div class="metric-sub">Across {len(filtered_df['Department'].unique())} department(s)</div>
    </div>
    <div class="metric-card" style="--card-accent: linear-gradient(90deg, #0284c7, #38bdf8);">
        <div class="metric-title">
            <span>Cohort Average</span>
            <span>📈</span>
        </div>
        <div class="metric-value">{avg_marks:.1f} <span style="font-size: 0.95rem; font-weight: 500; opacity: 0.7;">/ 100</span></div>
        <div class="metric-sub">Tier: {'A+ (Outstanding)' if avg_marks >= 90 else 'A (Excellent)' if avg_marks >= 80 else 'B (Good)'}</div>
    </div>
    <div class="metric-card" style="--card-accent: linear-gradient(90deg, #059669, #34d399);">
        <div class="metric-title">
            <span>Average Attendance</span>
            <span>⏱️</span>
        </div>
        <div class="metric-value">{avg_attendance:.1f}%</div>
        <div class="metric-sub">{'✅ Above minimum threshold' if avg_attendance >= 75 else '⚠️ Under 75% benchmark'}</div>
    </div>
    <div class="metric-card" style="--card-accent: linear-gradient(90deg, #e11d48, #f43f5e);">
        <div class="metric-title">
            <span>Top Performer</span>
            <span>⭐</span>
        </div>
        <div class="metric-value" style="font-size: clamp(1.2rem, 1.8vw, 1.6rem);">{top_student_row['Name']}</div>
        <div class="metric-sub">{top_student_row['Average']:.1f} avg marks • {top_student_row['Department']}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Consistent Plotly Visual Theme Config
# ---------------------------------------------------------
COLOR_MAP = {
    "CSE": "#4F46E5",   # Deep Indigo
    "AIML": "#06B6D4",  # Cyan
    "IT": "#10B981"     # Emerald
}
PLOTLY_CONFIG = {
    "responsive": True,
    "displayModeBar": False
}

def apply_chart_layout(fig, height=360):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=24, r=24, t=40, b=24),
        font=dict(family="Plus Jakarta Sans, sans-serif", size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            title_text=""
        ),
        xaxis=dict(
            gridcolor="rgba(128, 128, 128, 0.15)",
            linecolor="rgba(128, 128, 128, 0.2)"
        ),
        yaxis=dict(
            gridcolor="rgba(128, 128, 128, 0.15)",
            linecolor="rgba(128, 128, 128, 0.2)"
        )
    )
    return fig

# ---------------------------------------------------------
# Tabbed Dashboard Sections
# ---------------------------------------------------------
tab_overview, tab_subjects, tab_individual, tab_dataset = st.tabs([
    "📊 Performance Overview",
    "📚 Subject Analytics",
    "👤 Student Profile & Drilldown",
    "📋 Records & Data Explorer"
])

# =========================================================
# TAB 1: Performance Overview
# =========================================================
with tab_overview:
    # Row 1: Attendance by Student & Average Marks Comparison
    col_row1_a, col_row1_b = st.columns(2)

    with col_row1_a:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">📅 Attendance: Lowest Students</div>
            <div class="chart-subtitle">Students with the lowest attendance in the filtered cohort</div>
        </div>
        """, unsafe_allow_html=True)

        attendance_chart_df = filtered_df.sort_values(
            by="Attendance", ascending=True
        ).head(chart_student_limit).sort_values(by="Attendance", ascending=False)
        fig_att = px.bar(
            attendance_chart_df,
            x="Attendance",
            y="Name",
            color="Department",
            color_discrete_map=COLOR_MAP,
            orientation="h",
            labels={"Attendance": "Attendance (%)", "Name": "Student"}
        )
        fig_att.update_traces(
            hovertemplate='<b>%{y}</b> (%{customdata})<br>Attendance: <b>%{x}%</b><extra></extra>',
            customdata=attendance_chart_df["Department"],
            marker_line_width=1.5,
            marker_line_color="rgba(255,255,255,0.4)"
        )
        # 75% threshold line
        fig_att.add_vline(
            x=75,
            line_dash="dot",
            line_color="#ef4444",
            annotation_text="75% Min Benchmark",
            annotation_position="bottom right"
        )
        fig_att.update_xaxes(range=[0, 110])
        apply_chart_layout(fig_att, height=360)
        st.plotly_chart(fig_att, use_container_width=True, config=PLOTLY_CONFIG)

    with col_row1_b:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">🏆 Top Students by Average</div>
            <div class="chart-subtitle">Top performers across all five subject disciplines</div>
        </div>
        """, unsafe_allow_html=True)

        sorted_df = filtered_df.sort_values(by="Average", ascending=False).head(chart_student_limit)
        fig_marks = px.bar(
            sorted_df,
            x="Average",
            y="Name",
            color="Department",
            color_discrete_map=COLOR_MAP,
            orientation="h",
            labels={"Average": "Average Score", "Name": "Student"}
        )
        fig_marks.update_traces(
            hovertemplate='<b>%{y}</b> (%{customdata})<br>Average Marks: <b>%{x:.1f}</b><extra></extra>',
            customdata=sorted_df["Department"],
            marker_line_width=1.5,
            marker_line_color="rgba(255,255,255,0.4)"
        )
        fig_marks.update_xaxes(range=[0, 115])
        apply_chart_layout(fig_marks, height=360)
        st.plotly_chart(fig_marks, use_container_width=True, config=PLOTLY_CONFIG)

    # Row 2: Department Distribution & Attendance vs Marks Correlation
    col_row2_a, col_row2_b = st.columns(2)

    with col_row2_a:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">🍩 Students by Department</div>
            <div class="chart-subtitle">Cohort size by department with average attendance on hover</div>
        </div>
        """, unsafe_allow_html=True)

        dept_avg = filtered_df.groupby("Department").agg(
            Attendance=("Attendance", "mean"),
            StudentCount=("Name", "count")
        ).reset_index()

        fig_pie = px.pie(
            dept_avg,
            values="StudentCount",
            names="Department",
            hole=0.55,
            color="Department",
            color_discrete_map=COLOR_MAP
        )
        fig_pie.update_traces(
            textinfo="label+percent",
            hovertemplate="<b>%{label} Department</b><br>Students: %{value}<br>Avg Attendance: %{customdata:.1f}%<br>Share: %{percent}<extra></extra>",
            customdata=dept_avg["Attendance"]
        )
        fig_pie.update_layout(
            annotations=[dict(
                text=f"<b>{filtered_df['Attendance'].mean():.1f}%</b><br><span style='font-size:10px;opacity:0.7'>Cohort Avg</span>",
                x=0.5, y=0.5, font_size=14, showarrow=False,
                font=dict(family="Plus Jakarta Sans, sans-serif")
            )]
        )
        apply_chart_layout(fig_pie, height=360)
        st.plotly_chart(fig_pie, use_container_width=True, config=PLOTLY_CONFIG)

    with col_row2_b:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">⚡ Attendance vs Performance Correlation</div>
            <div class="chart-subtitle">Scatter analysis of attendance vs final score (bubble size = total marks)</div>
        </div>
        """, unsafe_allow_html=True)

        fig_scatter = px.scatter(
            filtered_df,
            x="Attendance",
            y="Average",
            color="Department",
            color_discrete_map=COLOR_MAP,
            size="Total Marks",
            hover_name="Name",
            labels={"Attendance": "Attendance (%)", "Average": "Average Marks"}
        )
        fig_scatter.update_traces(
            marker=dict(size=10, opacity=0.78, line=dict(width=1.2, color="white")),
            hovertemplate="<b>%{hovertext}</b><br>Attendance: %{x}%<br>Average Marks: %{y:.1f}<extra></extra>"
        )
        apply_chart_layout(fig_scatter, height=360)
        st.plotly_chart(fig_scatter, use_container_width=True, config=PLOTLY_CONFIG)

# =========================================================
# TAB 2: Subject-Wise Analytics
# =========================================================
with tab_subjects:
    col_sub_a, col_sub_b = st.columns([1, 1])

    with col_sub_a:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">📈 Subject Average & Peak Comparison</div>
            <div class="chart-subtitle">Cohort average vs highest recorded marks per subject</div>
        </div>
        """, unsafe_allow_html=True)

        subjects = SUBJECT_COLUMNS
        subject_stats = pd.DataFrame({
            "Subject": subjects,
            "Average Marks": [filtered_df[subject].mean() for subject in subjects],
            "Highest Marks": [filtered_df[subject].max() for subject in subjects]
        })

        fig_sub_line = go.Figure()
        fig_sub_line.add_trace(go.Bar(
            name="Cohort Mean",
            x=subject_stats["Subject"],
            y=subject_stats["Average Marks"],
            marker_color="#4F46E5",
            text=subject_stats["Average Marks"].round(1),
            textposition="outside"
        ))
        fig_sub_line.add_trace(go.Scatter(
            name="Highest Score",
            x=subject_stats["Subject"],
            y=subject_stats["Highest Marks"],
            mode="lines+markers",
            line=dict(color="#10B981", width=3, dash="dot"),
            marker=dict(size=9, symbol="diamond")
        ))
        fig_sub_line.update_yaxes(range=[0, 115], title="Marks")
        apply_chart_layout(fig_sub_line, height=370)
        st.plotly_chart(fig_sub_line, use_container_width=True, config=PLOTLY_CONFIG)

    with col_sub_b:
        st.markdown("""
        <div class="chart-container-card">
            <div class="chart-title">📊 Multi-Subject Breakdown per Student</div>
            <div class="chart-subtitle">Side-by-side grouped view of individual subject scores</div>
        </div>
        """, unsafe_allow_html=True)

        subject_chart_df = filtered_df.sort_values(
            by="Average", ascending=False
        ).head(chart_student_limit)
        melted_df = subject_chart_df.melt(
            id_vars=["Name", "Department"],
            value_vars=SUBJECT_COLUMNS,
            var_name="Subject",
            value_name="Marks"
        )

        fig_grouped = px.bar(
            melted_df,
            x="Marks",
            y="Name",
            color="Subject",
            barmode="group",
            orientation="h",
            color_discrete_sequence=["#4F46E5", "#06B6D4", "#F59E0B", "#10B981", "#F43F5E"]
        )
        fig_grouped.update_traces(
            hovertemplate="<b>%{x}</b><br>Subject: %{fullData.name}<br>Marks: <b>%{y}</b><extra></extra>"
        )
        fig_grouped.update_xaxes(range=[0, 110])
        apply_chart_layout(fig_grouped, height=370)
        st.plotly_chart(fig_grouped, use_container_width=True, config=PLOTLY_CONFIG)

# =========================================================
# TAB 3: Student Profile & Drilldown
# =========================================================
with tab_individual:
    st.markdown("""
    <div class="chart-container-card">
        <div class="chart-title">👤 Individual Student Performance Profile</div>
        <div class="chart-subtitle">Select any student to inspect their detailed scorecard, subject bars, and skills radar</div>
    </div>
    """, unsafe_allow_html=True)

    selected_student_name = st.selectbox(
        "Choose a Student to Inspect:",
        options=filtered_df["Name"].tolist(),
        index=0
    )

    student_data = filtered_df[filtered_df["Name"] == selected_student_name].iloc[0]

    prof_col1, prof_col2 = st.columns([1, 1])

    with prof_col1:
        grade_badge_color = "#10B981" if "A" in student_data["Grade"] else "#F59E0B"
        st.markdown(f"""
        <div class="student-badge-card">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem;">
                <div>
                    <h2 style="margin: 0; font-size: 1.5rem; font-weight: 800;">{student_data['Name']}</h2>
                    <span style="opacity: 0.7; font-size: 0.9rem;">Department of {student_data['Department']}</span>
                </div>
                <div style="background: {grade_badge_color}22; color: {grade_badge_color}; border: 1px solid {grade_badge_color}55; padding: 0.35rem 0.8rem; border-radius: 9999px; font-weight: 700; font-size: 0.85rem;">
                    {student_data['Grade']}
                </div>
            </div>
            
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.75rem; margin-top: 1.2rem;">
                <div style="background: rgba(128,128,128,0.06); padding: 0.85rem; border-radius: 10px;">
                    <div style="font-size: 0.75rem; opacity: 0.7; text-transform: uppercase;">Average Score</div>
                    <div style="font-size: 1.4rem; font-weight: 800; color: #4F46E5;">{student_data['Average']:.1f}</div>
                </div>
                <div style="background: rgba(128,128,128,0.06); padding: 0.85rem; border-radius: 10px;">
                    <div style="font-size: 0.75rem; opacity: 0.7; text-transform: uppercase;">Attendance</div>
                    <div style="font-size: 1.4rem; font-weight: 800; color: {'#10B981' if student_data['Attendance'] >= 75 else '#EF4444'};">{student_data['Attendance']}%</div>
                </div>
                <div style="background: rgba(128,128,128,0.06); padding: 0.85rem; border-radius: 10px;">
                    <div style="font-size: 0.75rem; opacity: 0.7; text-transform: uppercase;">Total Marks</div>
                    <div style="font-size: 1.4rem; font-weight: 800;">{student_data['Total Marks']} / 500</div>
                </div>
                <div style="background: rgba(128,128,128,0.06); padding: 0.85rem; border-radius: 10px;">
                    <div style="font-size: 0.75rem; opacity: 0.7; text-transform: uppercase;">Attendance Status</div>
                    <div style="font-size: 1.05rem; font-weight: 700;">{student_data['Attendance Status']}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##### 📝 Subject Scores & Progress")
        for subj in SUBJECT_COLUMNS:
            score = int(student_data[subj])
            st.write(f"**{subj}:** {score} / 100")
            st.progress(score / 100)

    with prof_col2:
        categories = SUBJECT_COLUMNS + ["Attendance"]
        student_values = [student_data[subject] for subject in SUBJECT_COLUMNS] + [student_data["Attendance"]]
        cohort_avg_values = [df_raw[subject].mean() for subject in SUBJECT_COLUMNS] + [df_raw["Attendance"].mean()]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=student_values + [student_values[0]],
            theta=categories + [categories[0]],
            fill='toself',
            name=student_data['Name'],
            line=dict(color='#4F46E5', width=2),
            fillcolor='rgba(79, 70, 229, 0.25)'
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=cohort_avg_values + [cohort_avg_values[0]],
            theta=categories + [categories[0]],
            fill='toself',
            name='Cohort Average',
            line=dict(color='#94A3B8', width=2, dash='dot'),
            fillcolor='rgba(148, 163, 184, 0.15)'
        ))
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    gridcolor="rgba(128, 128, 128, 0.2)"
                )
            ),
            title=dict(text=f"Skills Radar: {student_data['Name']} vs Cohort Average", font=dict(size=14)),
            height=370,
            margin=dict(l=40, r=40, t=50, b=40),
            legend=dict(orientation="h", y=-0.15)
        )
        apply_chart_layout(fig_radar, height=370)
        st.plotly_chart(fig_radar, use_container_width=True, config=PLOTLY_CONFIG)

# =========================================================
# TAB 4: Records & Data Explorer
# =========================================================
with tab_dataset:
    st.markdown("""
    <div class="chart-container-card">
        <div class="chart-title">📋 Student Performance Dataset</div>
        <div class="chart-subtitle">Explore raw records, sort columns, and export filtered reports</div>
    </div>
    """, unsafe_allow_html=True)

    display_df = filtered_df[[
        "Name", "Department", "Attendance", *SUBJECT_COLUMNS, "Average", "Grade", "Attendance Status"
    ]].copy()

    st.dataframe(
        display_df,
        use_container_width=True,
        column_config={
            "Attendance": st.column_config.ProgressColumn(
                "Attendance (%)",
                help="Student attendance rate",
                format="%d%%",
                min_value=0,
                max_value=100
            ),
            "Average": st.column_config.NumberColumn(
                "Average Marks",
                help="Mean of all five subjects",
                format="%.1f"
            ),
            **{
                subject: st.column_config.NumberColumn(subject, format="%d")
                for subject in SUBJECT_COLUMNS
            },
        },
        hide_index=True
    )

    # Download Export Button
    col_dl, col_space = st.columns([1, 3])
    with col_dl:
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Export Filtered Data (CSV)",
            data=csv_data,
            file_name="student_performance_filtered.csv",
            mime="text/csv",
            use_container_width=True
        )
