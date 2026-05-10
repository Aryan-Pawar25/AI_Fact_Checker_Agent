import google.generativeai as genai
import json

def test_gemini():
    api_key = "AIzaSyAcqJMaKUlH6uPIVgqYz0_9hculAyitMLA"
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-flash-latest')
    
    text = "The population of Tokyo is 14 million as of 2023. France is in Europe."
    prompt = f"""
    Extract at least 2 factual claims from the text below.
    FORMAT: Return ONLY a JSON array of objects.
    KEYS: "claim" (string), "context" (string).
    
    TEXT TO ANALYZE:
    {text}
    """
    
    print("Sending request to Gemini...")
    try:
        response = model.generate_content(prompt)
        print("Response received!")
        print(f"Full Response: {response}")
        print(f"Text Content: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_gemini()
