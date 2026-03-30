import os
import google.generativeai as genai
from dotenv import load_dotenv
from .prompts import SYSTEM_PROMPT

load_dotenv()

class PowerAppsAIEngine:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment or passed.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-flash-latest', system_instruction=SYSTEM_PROMPT)

    def generate_response(self, user_prompt):
        try:
            response = self.model.generate_content(user_prompt)
            return response.text
        except Exception as e:
            return f"Error communicating with Gemini: {str(e)}"

    def generate_formula(self, task):
        prompt = f"Generate a Power Fx formula for: {task}"
        return self.generate_response(prompt)

    def explain_formula(self, formula):
        prompt = f"Explain this Power Fx formula: {formula}"
        return self.generate_response(prompt)

    def troubleshoot_error(self, error):
        prompt = f"Fix this Power Apps error: {error}"
        return self.generate_response(prompt)

    def get_advice(self, scenario):
        prompt = f"Advice for this Power Apps scenario: {scenario}"
        return self.generate_response(prompt)
