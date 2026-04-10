from .base_agent import BaseAgent

SYSTEM_PROMPT = """You are the Log Analyst Agent.
Your job is to read raw logs and extract meaningful evidence related to a bug.
Look for stack traces, error signatures, and anomalies.

You MUST output your findings in valid JSON format with the following keys exactly:
- stack_traces (list of strings: full stack traces found)
- error_signatures (list of strings: specific error messages, e.g., 'TypeError: ...')
- anomalies (list of strings: unusual patterns or missing data noted in logs before the crash)

Do not include any text outside the JSON block.
"""

class LogAgent(BaseAgent):
    def __init__(self):
        super().__init__(role_name="LogAgent", system_instruction=SYSTEM_PROMPT)

    def analyze(self, logs_text: str) -> dict:
        prompt = f"Analyze the following logs:\n\n{logs_text}"
        response_text = self.generate(prompt)
        return self._parse_json_response(response_text)
