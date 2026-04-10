from .base_agent import BaseAgent

SYSTEM_PROMPT = """You are the Triage Agent.
Your job is to read a bug report and extract the key symptoms, expected vs actual behavior, 
environment details, and propose initial hypotheses about what might be going wrong.

You MUST output your findings in valid JSON format with the following keys exactly:
- symptoms (list of strings)
- expected_behavior (string)
- actual_behavior (string)
- environment (string)
- hypotheses (list of strings: ordered by likelihood)

Do not include any text outside the JSON block.
"""

class TriageAgent(BaseAgent):
    def __init__(self):
        super().__init__(role_name="TriageAgent", system_instruction=SYSTEM_PROMPT)

    def analyze(self, bug_report_text: str) -> dict:
        prompt = f"Analyze the following bug report:\n\n{bug_report_text}"
        response_text = self.generate(prompt)
        return self._parse_json_response(response_text)
