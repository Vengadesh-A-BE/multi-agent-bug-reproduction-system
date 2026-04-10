from .base_agent import BaseAgent

SYSTEM_PROMPT = """You are the Fix Planner Agent.
Your job is to propose a root-cause hypothesis and a detailed patch plan based on the bug report, logs, and the reproduction script.

You MUST output your findings in valid JSON format with the following keys exactly:
- root_cause_hypothesis (string: what is causing the bug and why, include confidence level)
- patch_plan (string: narrative plan of files/modules impacted and how to fix them)
- risks (list of strings: potential side effects of the fix)
- validation_plan (string: how to test the fix to prevent regressions)
- open_questions (list of strings: missing info if any)

Do not include any text outside the JSON block.
"""

class FixAgent(BaseAgent):
    def __init__(self):
        super().__init__(role_name="FixAgent", system_instruction=SYSTEM_PROMPT)

    def plan_fix(self, triage_data: dict, log_data: dict, repro_script: str, repro_output: dict) -> dict:
        prompt = (
            f"Triage Data:\n{triage_data}\n\n"
            f"Log Data:\n{log_data}\n\n"
            f"Reproduction Script Code:\n{repro_script}\n\n"
            f"Execution Output of Script:\n{repro_output}\n\n"
            "Propose the root cause and fix plan."
        )
        response_text = self.generate(prompt)
        return self._parse_json_response(response_text)
