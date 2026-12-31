
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from io import BytesIO
import os

API_URL = st.secrets.get(
    "API_URL",
    os.getenv("API_URL", "http://127.0.0.1:8000")
).rstrip("/")

st.sidebar.write("Connected API:", API_URL)

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="InsightFlow | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000"

# ==========================================
# 2. SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Overview"

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "history" not in st.session_state:
    st.session_state.history = []

# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #F8FAFC;
    }

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .brand {
        font-size: 25px;
        font-weight: 700;
        color: #2563EB;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #64748B;
        font-size: 14px;
        margin-bottom: 25px;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #E2E8F0;
        padding: 20px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #64748B;
    }

    div[data-testid="stMetricValue"] {
        color: #0F172A;
        font-weight: 700;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }

    h1, h2, h3 {
        color: #1E293B;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. HELPER FUNCTION: REVENUE CHART
# ==========================================

def show_revenue_chart(analysis):

    revenue = analysis.get("revenue_by_product", {})

    if not revenue:
        st.info("No product revenue information available.")
        return

    revenue_df = pd.DataFrame(
        list(revenue.items()),
        columns=["Product", "Revenue"]
    ).sort_values("Revenue", ascending=True)

    fig = px.bar(
        revenue_df,
        x="Revenue",
        y="Product",
        orientation="h",
        text_auto=True,
        color_discrete_sequence=["#3B82F6"]
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="#334155"),
        xaxis_title="Revenue",
        yaxis_title="",
        showlegend=False,
        margin=dict(l=10, r=20, t=20, b=10)
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E2E8F0"
    )

    fig.update_yaxes(showgrid=False)

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 5. HELPER FUNCTION: METRIC CARDS
# ==========================================

def show_metrics(analysis):

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total revenue",
        f"{analysis.get('total_revenue', 0):,.2f}"
    )

    col2.metric(
        "Units sold",
        f"{analysis.get('total_units_sold', 0):,}"
    )

    col3.metric(
        "Total records",
        f"{analysis.get('total_rows', 0):,}"
    )

# ==========================================
# 6. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">📊 InsightFlow</div>',
        unsafe_allow_html=True
    )

    st.caption("AI-powered data analytics")

    st.divider()

    st.markdown("### Navigation")

    st.radio(
        "Choose a page",
        ["Overview", "Data Analysis", "Reports"],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Backend status")

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=3
        )

        if response.ok:
            st.success("Backend connected")
        else:
            st.warning("Backend unavailable")

    except requests.exceptions.RequestException:
        st.error("Backend offline")

    st.divider()

    st.caption("InsightFlow · Portfolio Project")

# ==========================================
# 7. OVERVIEW PAGE
# ==========================================

if st.session_state.page == "Overview":

    st.title("Analytics Overview")

    st.markdown(
        '<p class="subtitle">Your business performance at a glance.</p>',
        unsafe_allow_html=True
    )

    analysis = st.session_state.analysis

    if analysis:

        st.subheader("Key performance indicators")

        show_metrics(analysis)

        st.divider()

        st.subheader("Revenue performance")

        show_revenue_chart(analysis)

        st.subheader("Business insight")

        best_product = analysis.get(
            "best_selling_product",
            "Not available"
        )

        st.info(
            f"Your highest-revenue product is **{best_product}**."
        )

    else:

        st.info(
            "Welcome to InsightFlow! "
            "Go to Data Analysis to upload your first CSV dataset."
        )

        st.markdown("### What you can do")

        col1, col2, col3 = st.columns(3)

        col1.markdown("**📁 Upload data**")
        col1.caption("Import your CSV datasets.")

        col2.markdown("**📊 Analyse data**")
        col2.caption("Calculate business performance.")

        col3.markdown("**📋 View reports**")
        col3.caption("Review your analysis history.")

# ==========================================
# 8. DATA ANALYSIS PAGE
# ==========================================

elif st.session_state.page == "Data Analysis":

    st.title("Data Analysis")

    st.markdown(
        '<p class="subtitle">Upload your dataset and discover business insights.</p>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.subheader("Upload your dataset")

        uploaded_file = st.file_uploader(
            "Select a CSV file",
            type=["csv"]
        )

        if uploaded_file:

            st.success(f"Selected: {uploaded_file.name}")

            if st.button("Analyse dataset", type="primary"):

                try:

                    with st.spinner("Analysing your dataset..."):

                        response = requests.post(
                            f"{API_URL}/api/analyze",
                            files={
                                "file": (
                                    uploaded_file.name,
                                    uploaded_file.getvalue(),
                                    "text/csv"
                                )
                            },
                            timeout=60
                        )

                        response.raise_for_status()

                        result = response.json()
                        analysis = result["analysis"]

                        st.session_state.analysis = analysis

                        st.session_state.history.append({
                            "filename": uploaded_file.name,
                            "analysis": analysis
                        })

                        st.session_state.preview = pd.read_csv(
                            BytesIO(uploaded_file.getvalue())
                        )

                    st.success("Analysis completed successfully!")

                except requests.exceptions.RequestException as error:
                    st.error(f"Backend connection error: {error}")

                except Exception as error:
                    st.error(f"Could not analyse this dataset: {error}")

    # Show results after analysis

    analysis = st.session_state.analysis

    if analysis:

        st.divider()

        st.subheader("Key performance indicators")

        show_metrics(analysis)

        st.divider()

        st.subheader("Revenue by product")

        show_revenue_chart(analysis)

        st.subheader("Business insights")

        best_product = analysis.get(
            "best_selling_product",
            "Not available"
        )

        st.info(
            f"Your highest-revenue product is **{best_product}**."
        )

        st.subheader("Data quality")

        missing_df = pd.DataFrame(
            list(analysis["missing_values"].items()),
            columns=["Column", "Missing values"]
        )

        st.dataframe(
            missing_df,
            use_container_width=True,
            hide_index=True
        )

        if "preview" in st.session_state:

            st.subheader("Dataset preview")

            st.dataframe(
                st.session_state.preview.head(10),
                use_container_width=True,
                hide_index=True
            )

        with st.expander("View statistical summary"):

            summary_df = pd.DataFrame(
                analysis["numeric_summary"]
            )

            st.dataframe(
                summary_df,
                use_container_width=True
            )

# ==========================================
# 9. REPORTS PAGE
# ==========================================

elif st.session_state.page == "Reports":

    st.title("Analysis Reports")

    st.markdown(
        '<p class="subtitle">Review datasets analysed during this session.</p>',
        unsafe_allow_html=True
    )

    if st.session_state.history:

        st.subheader("Recent analysis history")

        for index, report in enumerate(
            reversed(st.session_state.history),
            start=1
        ):

            analysis = report["analysis"]

            with st.container(border=True):

                st.markdown(
                    f"### {report['filename']}"
                )

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Revenue",
                    f"{analysis.get('total_revenue', 0):,.2f}"
                )

                col2.metric(
                    "Units sold",
                    analysis.get("total_units_sold", 0)
                )

                col3.metric(
                    "Records",
                    analysis.get("total_rows", 0)
                )

                st.caption(
                    f"Report #{index} · Highest-revenue product: "
                    f"{analysis.get('best_selling_product', 'N/A')}"
                )

    else:

        st.info(
            "No reports available yet. "
            "Analyse a CSV dataset to create your first report."
        )
