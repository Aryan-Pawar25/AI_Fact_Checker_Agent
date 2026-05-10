import streamlit as st

def claim_card(claim_data):
    """
    Displays a single claim verification result in a card format.
    """
    status = claim_data.get('status', 'Unknown')
    badge_class = f"status-{status.lower()}"
    
    st.markdown(f"""
    <div class="claim-card">
        <span class="confidence-text">Confidence: {claim_data.get('confidence_score', 0)*100:.1f}%</span>
        <div class="status-badge {badge_class}">{status}</div>
        <h4>Claim:</h4>
        <p>{claim_data.get('claim', 'No claim provided')}</p>
        <p><strong>Context:</strong> {claim_data.get('context', 'No context available')}</p>
        <hr>
        <p><strong>Verification:</strong> {claim_data.get('explanation', 'No explanation provided')}</p>
        {f'<div class="corrected-fact"><strong>Corrected Fact:</strong> {claim_data.get("corrected_fact")}</div>' if claim_data.get('corrected_fact') else ''}
    </div>
    """, unsafe_allow_html=True)

def stats_overview(results):
    """
    Displays summary statistics of the verification results.
    """
    if not results:
        return
    
    total = len(results)
    verified = sum(1 for r in results if r['status'] == 'Verified')
    inaccurate = sum(1 for r in results if r['status'] == 'Inaccurate')
    false_claims = sum(1 for r in results if r['status'] == 'False')
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Claims", total)
    col2.metric("Verified", verified)
    col3.metric("Inaccurate", inaccurate)
    col4.metric("False", false_claims)
