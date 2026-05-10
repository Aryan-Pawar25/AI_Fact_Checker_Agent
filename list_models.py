import google.generativeai as genai

def list_models():
    api_key = "AIzaSyAcqJMaKUlH6uPIVgqYz0_9hculAyitMLA"
    genai.configure(api_key=api_key)
    print("Available models:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_models()
