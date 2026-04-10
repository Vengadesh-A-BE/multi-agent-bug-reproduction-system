from .base_agent import BaseAgent

SYSTEM_PROMPT = """You are the Reproduction Agent.
Your job is to write a minimal Python script (a standalone script) that reproduces the failure described in the bug report and logs.

Since we are simulating the bug, you must mock the failing function locally within the script so that when it runs, it throws the exact error mentioned in the logs.

You MUST output your findings in valid JSON format with the following key exactly:
- script_code (string: the literal Python code that will reproduce the bug)

Do not include any text outside the JSON block.
"""

class ReproAgent(BaseAgent):
    def __init__(self):
        super().__init__(role_name="ReproAgent", system_instruction=SYSTEM_PROMPT)

    def generate_script(self, triage_data: dict, log_data: dict) -> dict:
        prompt = (
            f"Triage Data:\n{triage_data}\n\n"
            f"Log Data:\n{log_data}\n\n"
            "Write the minimal reproduction script."
        )
        response_text = self.generate(prompt)
        return self._parse_json_response(response_text)
