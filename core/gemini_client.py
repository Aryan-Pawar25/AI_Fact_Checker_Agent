import google.generativeai as genai
import json
import os
from typing import List, Dict

class GeminiFactChecker:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        # Using gemini-flash-latest
        self.model = genai.GenerativeModel('gemini-flash-latest')

    def extract_claims(self, text: str) -> List[Dict]:
        """
        Extracts factual claims from the provided text.
        """
        if not text:
            print("DEBUG: No text provided to extract_claims")
            return []

        prompt = f"""
        Extract at least 5 factual claims, statistics, or numerical statements from the text below.
        FORMAT: Return ONLY a JSON array of objects.
        KEYS: "claim" (string), "context" (string).
        
        TEXT TO ANALYZE:
        {text[:10000]}
        """
        
        try:
            response = self.model.generate_content(prompt)
            content = response.text.strip()
            
            # Remove markdown code blocks if present
            if "```" in content:
                content = content.split("```")[1]
                if content.startswith("json"):
                    content = content[4:].strip()
                content = content.split("```")[0].strip()
            
            print(f"DEBUG: Gemini Response Content: {content[:200]}...")
            
            data = json.loads(content)
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                # Search for any list within the dictionary
                for val in data.values():
                    if isinstance(val, list):
                        return val
            return []
        except Exception as e:
            print(f"DEBUG: Extraction Error: {str(e)}")
            return []

    def verify_claim(self, claim: str) -> Dict:
        """
        Verifies a single claim using Gemini's knowledge.
        """
        prompt = f"""
        Verify this claim: "{claim}"
        
        Return a JSON object with:
        - "status": "Verified", "Inaccurate", or "False"
        - "explanation": Reasoning.
        - "corrected_fact": Latest fact (null if Verified).
        - "confidence_score": Float 0.0 to 1.0.
        """
        
        try:
            response = self.model.generate_content(prompt)
            content = response.text.strip()
            
            print(f"RAW VERIFICATION RESPONSE for '{claim[:30]}...': {content}")
            
            return json.loads(content)
        except Exception as e:
            print(f"Error verifying claim: {e}")
            return {
                "status": "Inaccurate",
                "explanation": f"Verification error: {str(e)}",
                "corrected_fact": None,
                "confidence_score": 0.0
            }
