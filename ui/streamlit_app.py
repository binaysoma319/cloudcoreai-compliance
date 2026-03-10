import streamlit as st
import sys
import os
import tempfile
import json

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from app.rag_pipeline import ingest_document, check_control
from app.compliance_checks import FRAMEWORKS

st.set_page_config(
    page_title="CloudCore AI — Compliance",
    page_icon="☁",
    layout="wide"
)

# Header
st.markdown("""
    <h1 style='color:#2563ff'>☁ CloudCore AI</h1>
    <h3 style='color:#444'>Compliance Gap Analyzer</h3>
    <p style='color:#888'>Powered by Azure OpenAI | 
    HIPAA & SOC2 Ready</p><hr>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.markdown("---")

    framework = st.selectbox(
        "📋 Compliance Framework",
        ["SOC2", "HIPAA"]
    )

    uploaded_file = st.file_uploader(
        "📄 Upload Policy Document (PDF)",
        type=["pdf"]
    )

    analyze_btn = st.button(
    "Run Analysis",
)

    st.markdown("---")
    st.markdown("""
    **CloudCore AI**
    AI Infrastructure for
    Fintech & Healthcare IT

    cloudcoreai.com
    """)

# Main
if uploaded_file and analyze_btn:

    with tempfile.NamedTemporaryFile(
        delete=False, suffix=".pdf"
    ) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    with st.spinner("📥 Processing document..."):
        chunks = ingest_document(tmp_path)
        st.success(
            f"✅ Document processed — "
            f"{chunks} sections analyzed"
        )

    controls = FRAMEWORKS[framework]
    results = []

    st.markdown(f"### 📊 {framework} Analysis")
    progress = st.progress(0)
    status = st.empty()

    for i, control in enumerate(controls):
        status.text(
            f"Analyzing control {i+1} of {len(controls)}...")
        result = check_control(control, framework)
        results.append(result)
        progress.progress((i + 1) / len(controls))

    status.empty()
    progress.empty()

    # Metrics
    met = sum(1 for r in results if r.get("status") == "MET")
    partial = sum(1 for r in results if r.get("status") == "PARTIAL")
    not_met = sum(1 for r in results if r.get("status") == "NOT MET")
    score = int((met + partial * 0.5) / len(controls) * 100)

    st.markdown("### 📈 Summary")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("✅ Met", met)
    c2.metric("⚠️ Partial", partial)
    c3.metric("❌ Not Met", not_met)
    c4.metric("🎯 Score", f"{score}%")

    st.progress(score / 100)
    st.markdown("---")

    # Results
    st.markdown("### 📋 Detailed Results")
    for result in results:
        status_val = result.get("status", "UNKNOWN")
        icon = (
            "✅" if status_val == "MET"
            else "⚠️" if status_val == "PARTIAL"
            else "❌"
        )

        with st.expander(
            f"{icon} {result.get('control', '')[:65]}"
        ):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Status:** {status_val}")
                st.markdown(
                    f"**Evidence:**  \n"
                    f"{result.get('evidence', 'None')}"
                )
            with col2:
                st.markdown(
                    f"**Gap:**  \n"
                    f"{result.get('gap', 'None')}"
                )
                st.markdown(
                    f"**Recommendation:**  \n"
                    f"{result.get('recommendation', 'None')}"
                )

    # Download
    report = {
        "framework": framework,
        "score": f"{score}%",
        "summary": {
            "met": met, 
            "partial": partial, 
            "not_met": not_met
        },
        "controls": results
    }

    st.download_button(
        label="📥 Download Report (JSON)",
        data=json.dumps(report, indent=2),
        file_name=f"cloudcoreai_{framework}_report.json",
        mime="application/json"
    )

    os.unlink(tmp_path)

else:
    st.markdown("""
    ## 👋 Welcome to CloudCore AI

    ### How it works:
    1. 📄 Upload your company policy PDF
    2. 📋 Select SOC2 or HIPAA
    3. 🔍 Click Run Analysis
    4. 📊 Get instant compliance gap report

    ---
    ### What we check:
    - **SOC2** — 10 security controls
    - **HIPAA** — 10 PHI protection controls

    ---
    *Your documents stay within your 
    Azure environment — fully private*
    """)
