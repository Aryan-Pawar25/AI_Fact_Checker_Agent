import pandas as pd
import io

def generate_csv_report(verification_results):
    """
    Generates a CSV report from verification results.
    
    Args:
        verification_results (list): List of dicts containing claim data.
        
    Returns:
        bytes: CSV data for download.
    """
    df = pd.DataFrame(verification_results)
    # Ensure columns are in a logical order
    columns = ['claim', 'status', 'confidence_score', 'explanation', 'corrected_fact', 'context']
    df = df[columns]
    
    output = io.BytesIO()
    df.to_csv(output, index=False)
    return output.getvalue()
