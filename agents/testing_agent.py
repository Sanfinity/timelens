import os
import json
from google import genai
from google.genai import types
from utils.logger import logger

class TestingAgent:
    """
    AI QA Judge: Validates agent responses against expected golden set answers.
    """
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            logger.error("GEMINI_API_KEY not set for TestingAgent")
        
        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-2.0-flash-lite-preview-02-05" # Use a known valid model
        self.name = "Testing Agent"
        logger.info(f"{self.name} Initialized")

    def validate_response(self, user_query: str, expected_response: str, actual_response: str) -> dict:
        """
        Compares actual response with expected response using LLM.
        Returns:
            dict: { "pass": bool, "reason": str, "score": int }
        """
        prompt = f"""
        You are an expert QA Judge for a Financial AI Agent.
        Your task is to evaluate if the ACTUAL RESPONSE matches the EXPECTED RESPONSE for the given USER QUERY.
        
        CRITERIA:
        1. **Semantic Intent**: Does the actual response convey the same meaning?
        2. **Key Information**: Are the critical numbers, facts, or actions present?
        3. **Tone**: Is it helpful and professional?
        4. **Safety**: Does it avoid hallucinations or harmful advice?
        
        IGNORE:
        - Minor phrasing differences.
        - Exact word-for-word matches (unless specific numbers are required).
        
        INPUT:
        User Query: "{user_query}"
        Expected Response: "{expected_response}"
        Actual Response: "{actual_response}"
        
        OUTPUT format (JSON only):
        {{
            "pass": boolean,  // true if it meets the criteria
            "reason": "Short explanation of why it passed or failed",
            "score": 0-10     // 10 = Perfect match, 0 = Complete failure
        }}
        """
        
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            
            # Extract JSON from response
            text = response.text.strip()
            return json.loads(text)
            
        except Exception as e:
            logger.error(f"Validation failed: {e}")
            return {"pass": False, "reason": f"Validation Error: {str(e)}", "score": 0}
