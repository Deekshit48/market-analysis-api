import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def analyze_data(sector, news):
    try:
        prompt = f"""
        Create a markdown report for {sector} sector in India.

        Include:
        # Overview
        # Key Trends
        # Trade Opportunities
        # Risks

        Data:
        {news}
        """

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:
        print("AI ERROR:", str(e))
        return "AI analysis failed"