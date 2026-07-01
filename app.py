import streamlit as st
from utils import analyze_claim

# -- Page Configuration -------------------------------------------------------
st.set_page_config(
    page_title="SourceSense",
    page_icon="S",
    layout="centered"
)

# -- Custom CSS ----------------------------------------------------------------
st.markdown("""
    <style>
        .main { max-width: 800px; margin: auto; }

        .strength-strong  { background:#1a7a4a; color:white; padding:6px 16px; border-radius:20px; font-weight:600; font-size:14px; }
        .strength-moderate{ background:#a86b00; color:white; padding:6px 16px; border-radius:20px; font-weight:600; font-size:14px; }
        .strength-mixed   { background:#5a5a9e; color:white; padding:6px 16px; border-radius:20px; font-weight:600; font-size:14px; }
        .strength-limited { background:#8b1a1a; color:white; padding:6px 16px; border-radius:20px; font-weight:600; font-size:14px; }

        .section-card {
            background: #1e1e2e;
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 16px;
            border: 1px solid #2e2e3e;
        }

        .bias-card {
            background: #2a2a3e;
            border-radius: 8px;
            padding: 14px 18px;
            margin-bottom: 10px;
            border-left: 4px solid #7c6af7;
        }

        .disclaimer-box {
            background: #1a2a3a;
            border: 1px solid #2a4a6a;
            border-left: 4px solid #4a8abf;
            border-radius: 8px;
            padding: 16px 20px;
            margin-top: 24px;
            color: #a0b8d0;
            font-size: 13px;
            line-height: 1.6;
        }

        h1 { font-size: 2rem !important; font-weight: 700 !important; }
        .subtitle { color: #888; font-size: 15px; margin-top: -12px; margin-bottom: 24px; }
        .section-title { font-size: 13px; font-weight: 600; color: #888; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)


# -- Header -------------------------------------------------------------------
st.markdown("# SourceSense")
st.markdown('<p class="subtitle">AI-Assisted Evidence Analysis Tool</p>', unsafe_allow_html=True)
st.divider()

# -- Claim Input --------------------------------------------------------------
claim = st.text_area(
    label="Enter a claim to analyze",
    placeholder="e.g. Coffee dehydrates you.  /  Creatine damages kidneys.  /  AI will replace all software engineers.",
    height=100
)

analyze_button = st.button("Analyze Claim", type="primary", use_container_width=True)

# -- Analysis Output ----------------------------------------------------------
if analyze_button:

    if not claim.strip():
        st.warning("Please enter a claim before analyzing.")

    else:
        with st.spinner("Analyzing claim..."):
            try:
                result = analyze_claim(claim)

                st.divider()

                # -- Evidence Strength Indicator ------------------------------
                strength = result.get("evidence_strength", "Unknown")
                strength_class = {
                    "Strong":   "strength-strong",
                    "Moderate": "strength-moderate",
                    "Mixed":    "strength-mixed",
                    "Limited":  "strength-limited"
                }.get(strength, "strength-limited")

                st.markdown('<p class="section-title">Evidence Strength</p>', unsafe_allow_html=True)
                st.markdown(
                    f'<span class="{strength_class}">{strength}</span>',
                    unsafe_allow_html=True
                )
                st.markdown("<br>", unsafe_allow_html=True)

                # -- Summary --------------------------------------------------
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.markdown('<p class="section-title">Summary</p>', unsafe_allow_html=True)
                st.write(result.get("summary", "No summary available."))
                st.markdown('</div>', unsafe_allow_html=True)

                # -- Supporting & Opposing Evidence ---------------------------
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown('<div class="section-card">', unsafe_allow_html=True)
                    st.markdown('<p class="section-title">Supporting Evidence</p>', unsafe_allow_html=True)
                    for point in result.get("supporting_evidence", []):
                        st.markdown(f"- {point}")
                    st.markdown('</div>', unsafe_allow_html=True)

                with col2:
                    st.markdown('<div class="section-card">', unsafe_allow_html=True)
                    st.markdown('<p class="section-title">Opposing Evidence</p>', unsafe_allow_html=True)
                    for point in result.get("opposing_evidence", []):
                        st.markdown(f"- {point}")
                    st.markdown('</div>', unsafe_allow_html=True)

                # -- Bias Detector --------------------------------------------
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.markdown('<p class="section-title">Bias Detector</p>', unsafe_allow_html=True)
                biases = result.get("biases", [])
                if biases:
                    for bias in biases:
                        st.markdown(
                            f'<div class="bias-card"><strong>{bias.get("name", "")}</strong><br>'
                            f'<span style="color:#b0b0c0;font-size:14px;">{bias.get("explanation", "")}</span></div>',
                            unsafe_allow_html=True
                        )
                else:
                    st.markdown('<span style="color:#888;">No significant biases detected.</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

                # -- Limitations ----------------------------------------------
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.markdown('<p class="section-title">Limitations & Uncertainty</p>', unsafe_allow_html=True)
                st.write(result.get("limitations", "No limitations provided."))
                st.markdown('</div>', unsafe_allow_html=True)

                # -- Responsible AI Disclaimer --------------------------------
                st.markdown(
                    '<div class="disclaimer-box">'
                    '<strong>Responsible AI Notice</strong><br><br>'
                    'This analysis is AI-generated and is intended to assist critical thinking. '
                    'It should not be considered definitive evidence, factual verification, or professional advice. '
                    'Users should consult reliable sources before making important decisions.'
                    '</div>',
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f"Something went wrong during analysis. Please try again.\n\nDetails: {e}")