# AI-Powered Fact Checker

A professional, modern Streamlit application that extracts and verifies factual claims from PDF documents using the Gemini 1.5 API.

## 🚀 Features

- **PDF Text Extraction**: Seamlessly extracts text from uploaded PDF files.
- **AI Claim Identification**: Automatically identifies significant factual claims, statistics, dates, and numerical information.
- **Automated Verification**: Verifies claims against factual data using Gemini AI.
- **Interactive Dashboard**:
    - Summary metrics (Total, Verified, Inaccurate, False).
    - Result cards with colored status badges (Green/Yellow/Red).
    - Confidence scores for each verification.
    - Corrected facts for inaccurate/false claims.
- **Downloadable Reports**: Export verification results as a CSV file.
- **Modern UI**: Professional design with responsive layout and sidebar navigation.

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **AI**: Gemini API (Google Generative AI)
- **PDF Processing**: PyPDF2
- **Data Handling**: Pandas

## 📦 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd fact-checker-app
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Get a Gemini API Key**:
   - Visit [Google AI Studio](https://aistudio.google.com/) to obtain your API key.

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

## ☁️ Deployment on Streamlit Cloud

1. Push this repository to GitHub.
2. Connect your GitHub account to [Streamlit Cloud](https://share.streamlit.io/).
3. Create a new app and select this repository.
4. (Optional) Add your `GEMINI_API_KEY` to the App Secrets in Streamlit Cloud settings.

## 📁 Project Structure

```text
├── app.py              # Main Streamlit application
├── core/
│   ├── pdf_handler.py      # PDF text extraction logic
│   ├── gemini_client.py    # Gemini API integration
│   └── report_generator.py # CSV report generation
├── ui/
│   ├── styles.py           # Custom CSS styling
│   └── components.py       # Reusable UI components
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```
