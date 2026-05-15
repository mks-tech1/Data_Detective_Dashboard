import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ─────────────────────────────────────────
#  PAGE CONFIG  (must be first st command)
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Data Detective | Stolen Smart Lens",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────
#  CUSTOM CSS  – dark detective theme
# ─────────────────────────────────────────
st.markdown("""
<style>
    /* Background */
    .stApp { background-color: #0d1117; color: #e6edf3; }

    /* Metric cards */
    [data-testid="metric-container"] {
        background: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 16px;
    }

    /* Section headers */
    .section-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #f0c040;
        border-left: 4px solid #f0c040;
        padding-left: 10px;
        margin: 20px 0 10px 0;
    }

    /* Culprit banner */
    .culprit-box {
        background: linear-gradient(135deg, #1a0a00, #3d1a00);
        border: 2px solid #f0c040;
        border-radius: 12px;
        padding: 24px;
        text-align: center;
        font-size: 1.6rem;
        font-weight: 800;
        color: #f0c040;
        letter-spacing: 1px;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/detective.png", width=80)
    st.title("🔍 Data Detective")
    st.caption("The Stolen Smart Lens Case")
    st.markdown("---")

    st.markdown("### 📂 Upload Dataset")
    uploaded_file = st.file_uploader("Drop your CSV/Excel here", type=["csv", "xlsx"])

    st.markdown("---")
    st.markdown("### 🎛️ Filters")
    # Filters will populate dynamically after data is loaded (see below)
    filter_placeholder = st.empty()

    st.markdown("---")
    st.info("💡 Upload the dataset given on event day to begin investigation.")

# ─────────────────────────────────────────
#  MAIN HEADER
# ─────────────────────────────────────────
st.markdown("""
<h1 style='color:#f0c040; margin-bottom:0;'>🕵️ The Data Detective</h1>
<h3 style='color:#8b949e; margin-top:4px;'>Case File: The Stolen Smart Lens</h3>
<hr style='border-color:#30363d;'>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
#  CASE BRIEF  (always visible)
# ─────────────────────────────────────────
with st.expander("📋 Case Brief — Click to Read", expanded=True):
    st.markdown("""
    > **Yesterday at 10:00 PM**, the prototype for an **AI-Powered Smart Lens** disappeared
    > from the department's Advanced Computing Research Lab.
    > There is a thief among us. Your team must **analyze the data, follow the clues,
    > and identify the culprit.**
    """)

st.markdown("---")

# ─────────────────────────────────────────
#  IF NO FILE — show instructions
# ─────────────────────────────────────────
if uploaded_file is None:
    st.markdown("""
    <div style='text-align:center; padding: 60px 0; color:#8b949e;'>
        <h2>📁 No Dataset Loaded Yet</h2>
        <p style='font-size:1.1rem;'>Upload your CSV or Excel file from the sidebar to begin the investigation.</p>
        <p>The dashboard will auto-populate with charts, filters, and analysis.</p>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────
#  IF FILE UPLOADED — full dashboard
# ─────────────────────────────────────────
else:
    # Load data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success(f"✅ Dataset loaded! {df.shape[0]} rows × {df.shape[1]} columns")

    # ── Dynamic sidebar filter ──────────────────
    all_columns = df.columns.tolist()
    with filter_placeholder:
        filter_col = st.selectbox("Filter by Column", ["None"] + all_columns)
        if filter_col != "None":
            unique_vals = df[filter_col].dropna().unique().tolist()
            selected_val = st.selectbox("Select Value", ["All"] + [str(v) for v in unique_vals])
            if selected_val != "All":
                df = df[df[filter_col].astype(str) == selected_val]

    # ══════════════════════════════════════════
    #  SECTION 1 — KPI Cards
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">📊 Quick Stats</div>', unsafe_allow_html=True)

    num_cols = df.select_dtypes(include="number").columns.tolist()
    cat_cols = df.select_dtypes(exclude="number").columns.tolist()

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("📁 Total Records", df.shape[0])
    kpi2.metric("📌 Total Columns", df.shape[1])
    kpi3.metric("🔢 Numeric Fields", len(num_cols))
    kpi4.metric("🔤 Category Fields", len(cat_cols))

    st.markdown("---")

    # ══════════════════════════════════════════
    #  SECTION 2 — Raw Data Preview
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">🗂️ Raw Data Preview</div>', unsafe_allow_html=True)
    with st.expander("Show / Hide Data Table"):
        st.dataframe(df, use_container_width=True)

    st.markdown("---")

    # ══════════════════════════════════════════
    #  SECTION 3 — EDA Charts (auto-generated)
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">🔍 Exploratory Analysis</div>', unsafe_allow_html=True)

    col_left, col_right = st.columns(2)

    # Chart 1 — Bar chart (pick any 2 columns)
    with col_left:
        if len(cat_cols) > 0 and len(num_cols) > 0:
            x_col = st.selectbox("X-axis (Category)", cat_cols, key="bar_x")
            y_col = st.selectbox("Y-axis (Number)", num_cols, key="bar_y")
            fig_bar = px.bar(
                df, x=x_col, y=y_col,
                title=f"{y_col} by {x_col}",
                color=y_col,
                color_continuous_scale="YlOrRd",
                template="plotly_dark"
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info("Need at least 1 category column and 1 numeric column for bar chart.")

    # Chart 2 — Distribution / Histogram
    with col_right:
        if len(num_cols) > 0:
            hist_col = st.selectbox("Distribution of", num_cols, key="hist")
            fig_hist = px.histogram(
                df, x=hist_col,
                title=f"Distribution of {hist_col}",
                color_discrete_sequence=["#f0c040"],
                template="plotly_dark"
            )
            st.plotly_chart(fig_hist, use_container_width=True)
        else:
            st.info("No numeric columns found for histogram.")

    # Chart 3 — Line chart (if time/numeric column exists)
    if len(num_cols) >= 2:
        st.markdown('<div class="section-title">📈 Trend Analysis</div>', unsafe_allow_html=True)
        line_x = st.selectbox("X-axis (Time/Index)", num_cols, key="line_x")
        line_y = st.selectbox("Y-axis (Value)", num_cols, key="line_y")
        fig_line = px.line(
            df.sort_values(line_x), x=line_x, y=line_y,
            title=f"{line_y} over {line_x}",
            color_discrete_sequence=["#f0c040"],
            template="plotly_dark"
        )
        st.plotly_chart(fig_line, use_container_width=True)

    # Chart 4 — Correlation Heatmap
    if len(num_cols) >= 2:
        st.markdown('<div class="section-title">🌡️ Correlation Heatmap (Find Hidden Links)</div>', unsafe_allow_html=True)
        corr = df[num_cols].corr()
        fig_heat = px.imshow(
            corr,
            color_continuous_scale="RdYlGn",
            title="Correlation Between Variables",
            template="plotly_dark"
        )
        st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown("---")

    # ══════════════════════════════════════════
    #  SECTION 4 — Missing Values Check
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">⚠️ Data Quality Check</div>', unsafe_allow_html=True)
    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]
    missing["Missing %"] = (missing["Missing Values"] / len(df) * 100).round(2)
    st.dataframe(missing, use_container_width=True)

    st.markdown("---")

    # ══════════════════════════════════════════
    #  SECTION 5 — Suspect Analysis
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">🕵️ Suspect Analysis</div>', unsafe_allow_html=True)

    if len(cat_cols) > 0 and len(num_cols) > 0:
        suspect_col = st.selectbox("Who are the suspects? (Pick name/ID column)", cat_cols, key="suspect")
        score_col   = st.selectbox("Suspicion score column?", num_cols, key="score")

        suspect_df = df.groupby(suspect_col)[score_col].sum().reset_index()
        suspect_df.columns = ["Suspect", "Suspicion Score"]
        suspect_df = suspect_df.sort_values("Suspicion Score", ascending=False)

        fig_suspect = px.bar(
            suspect_df,
            x="Suspect", y="Suspicion Score",
            title="Suspicion Score per Suspect",
            color="Suspicion Score",
            color_continuous_scale="Reds",
            template="plotly_dark"
        )
        st.plotly_chart(fig_suspect, use_container_width=True)

        top_suspect = suspect_df.iloc[0]["Suspect"]
    else:
        top_suspect = "Unknown"

    st.markdown("---")

    # ══════════════════════════════════════════
    #  SECTION 6 — Team's Conclusion
    # ══════════════════════════════════════════
    st.markdown('<div class="section-title">🎯 Team Conclusion</div>', unsafe_allow_html=True)

    culprit_name = st.text_input("📝 Enter Culprit Name (your team's final answer)", value=top_suspect)
    evidence     = st.text_area("📋 Evidence / Reasoning", placeholder="Explain why you think this person is the culprit based on data...")

    if culprit_name:
        st.markdown(f"""
        <div class="culprit-box">
            🔍 THE CULPRIT IS: {culprit_name.upper()} 🔍
        </div>
        """, unsafe_allow_html=True)

    if evidence:
        st.markdown("**Our Evidence:**")
        st.info(evidence)

    st.markdown("---")
    st.caption("Built with ❤️ by Team Data Detectives | Department of Data Science | 16th May 2026")
