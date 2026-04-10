import json
from google import genai
from google.genai import types
import config

class BaseAgent:
    def __init__(self, role_name: str, system_instruction: str):
        self.role_name = role_name
        self.system_instruction = system_instruction
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)
        self.model_name = config.MODEL_NAME

    def generate(self, prompt: str) -> str:
        """Sends a prompt to Gemini and returns the raw text response."""
        generate_config = types.GenerateContentConfig(
            system_instruction=self.system_instruction,
            temperature=0.2, # Low temperature for more deterministic, analytical responses
        )

        print(f"[{self.role_name}] Analyzing...")
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=generate_config,
            )
            return response.text
        except Exception as e:
            print(f"[{self.role_name}] Error during generation: {e}")
            return f"{{\"error\": \"API Error: {e}\"}}"

    def _parse_json_response(self, text: str) -> dict:
        """Helper to strip markdown and parse JSON safely."""
        try:
            clean_text = text.replace("```json", "").replace("```", "").strip()
            data = json.loads(clean_text)
            # Traceability: Print the agent's decision/output to console
            print(f"[{self.role_name}] Output: {json.dumps(data, indent=2)}")
            return data
        except json.JSONDecodeError as e:
            print(f"[{self.role_name}] Failed to parse JSON: {e}")
            print(f"[{self.role_name}] Raw output: {text}")
            return {"error": "Failed to parse JSON output", "raw_output": text}
