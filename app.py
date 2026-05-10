import streamlit as st
import os
from core.pdf_handler import extract_text_from_pdf
from core.gemini_client import GeminiFactChecker
from core.report_generator import generate_csv_report
from ui.styles import apply_custom_styles
from ui.components import claim_card, stats_overview

# Page Configuration
st.set_page_config(
    page_title="AI Fact Checker",
    page_icon="🔍",
    layout="wide"
)

# Apply CSS
apply_custom_styles()

# Sidebar
st.sidebar.title("🔍 FactChecker AI")
st.sidebar.markdown("---")
api_key = st.sidebar.text_input("Gemini API Key", type="password")
show_raw = st.sidebar.checkbox("Show Raw AI Responses (Debug)")
st.sidebar.info("Upload a PDF document to identify and verify factual claims, statistics, and dates.")

# Main Title
st.title("AI-Powered Fact Checking Dashboard")
st.markdown("Automated claim extraction and verification using Gemini 1.5 Flash.")

# Initialize Session State
if 'results' not in st.session_state:
    st.session_state.results = []
if 'is_processing' not in st.session_state:
    st.session_state.is_processing = False

# Input Section
tabs = st.tabs(["PDF Upload", "Manual Text Input"])

with tabs[0]:
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    analyze_pdf = st.button("Analyze PDF", key="pdf_btn")

with tabs[1]:
    manual_text = st.text_area("Paste text here to extract claims", height=200)
    analyze_manual = st.button("Analyze Text", key="manual_btn")

input_text = ""
if analyze_pdf and uploaded_file:
    if not api_key:
        st.warning("Please enter your API Key first.")
    else:
        with st.spinner("Extracting text from PDF..."):
            input_text = extract_text_from_pdf(uploaded_file)
            if not input_text:
                st.error("No text could be extracted from the PDF. Is it a scanned image?")
elif analyze_manual and manual_text:
    if not api_key:
        st.warning("Please enter your API Key first.")
    else:
        input_text = manual_text

if input_text:
    st.session_state.is_processing = True
    st.session_state.results = []
    
    with st.spinner("Analyzing claims with Gemini..."):
        checker = GeminiFactChecker(api_key)
        claims = checker.extract_claims(input_text)
        
        if not claims:
            st.error("AI failed to extract claims. Check the terminal logs for details.")
            st.info("Try pasting the text manually in the 'Manual Text Input' tab to rule out PDF issues.")
            st.session_state.is_processing = False
        else:
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i, claim_obj in enumerate(claims):
                current_claim = claim_obj.get('claim', 'Unknown')
                status_text.text(f"Verifying ({i+1}/{len(claims)}): {current_claim[:50]}...")
                verification = checker.verify_claim(current_claim)
                
                result = {**claim_obj, **verification}
                st.session_state.results.append(result)
                progress_bar.progress((i + 1) / len(claims))
            
            status_text.text("✅ Verification complete!")
            st.session_state.is_processing = False

# Debug section
if show_raw and st.session_state.results:
    with st.expander("Raw AI Results Data"):
        st.json(st.session_state.results)

# Display Results
if st.session_state.results:
    st.markdown("---")
    stats_overview(st.session_state.results)
    
    col_download, col_empty = st.columns([1, 4])
    report_data = generate_csv_report(st.session_state.results)
    col_download.download_button(
        label="📥 Download Report (CSV)",
        data=report_data,
        file_name="fact_check_report.csv",
        mime="text/csv"
    )
    
    st.markdown("### Detailed Analysis")
    for result in st.session_state.results:
        claim_card(result)
elif not (uploaded_file or manual_text):
    st.info("Please upload a PDF or paste text to begin.")
