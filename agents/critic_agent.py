from .base_agent import BaseAgent

SYSTEM_PROMPT = """You are the Reviewer/Critic Agent.
Your job is to challenge the assumptions of the Fix Planner Agent, check whether the reproduction script is truly minimal, and verify if the proposed fix plan is safe.

You MUST output your findings in valid JSON format with the following keys exactly:
- is_repro_minimal (boolean)
- repro_critique (string: what could be improved or simplified)
- is_fix_safe (boolean)
- fix_critique (string: edge cases missed, potential regressions)
- final_recommendation (string: go/no-go on the fix plan)

Do not include any text outside the JSON block.
"""

class CriticAgent(BaseAgent):
    def __init__(self):
        super().__init__(role_name="CriticAgent", system_instruction=SYSTEM_PROMPT)

    def review(self, repro_script: str, fix_plan: dict) -> dict:
        prompt = (
            f"Reproduction Script:\n{repro_script}\n\n"
            f"Fix Plan:\n{fix_plan}\n\n"
            "Review the reproduction script and the fix plan."
        )
        response_text = self.generate(prompt)
        return self._parse_json_response(response_text)
