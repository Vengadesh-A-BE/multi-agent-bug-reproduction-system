import json
from agents.triage_agent import TriageAgent
from agents.log_agent import LogAgent
from agents.repro_agent import ReproAgent
from agents.fix_agent import FixAgent
from agents.critic_agent import CriticAgent
from tools.code_runner import run_python_script
from tools.log_parser import extract_stack_traces, filter_logs_by_level
from tools.file_search import search_in_files

class Orchestrator:
    def __init__(self):
        self.triage = TriageAgent()
        self.log_analyst = LogAgent()
        self.repro_agent = ReproAgent()
        self.fix_agent = FixAgent()
        self.critic = CriticAgent()

    def run(self, bug_report_path: str, logs_path: str, output_path: str):
        print("--- Starting Multi-Agent Bug Diagnostics Workflow ---")
        
        # 1. Read Inputs
        print("[Orchestrator] Reading bug report and logs...")
        with open(bug_report_path, 'r') as f:
            bug_report_content = f.read()
        with open(logs_path, 'r') as f:
            logs_content = f.read()

        # 2. Programmatic Tool Usage (Log Parsing & File Search)
        print("\n[Tool Call] extract_stack_traces(logs_content)")
        programmatic_traces = extract_stack_traces(logs_content)
        print(f"[Tool Result] Extracted {len(programmatic_traces)} stack traces.")

        print("\n[Tool Call] filter_logs_by_level(logs_content, 'ERROR')")
        error_logs = filter_logs_by_level(logs_content, "ERROR")
        print(f"[Tool Result] Found {len(error_logs)} error logs.")
        
        print("\n[Tool Call] search_in_files('TypeError', 'data')")
        search_results = search_in_files("TypeError", "data")
        print(f"[Tool Result] Found {len(search_results.get('matches', []))} matches in files.")

        # 3. Triage & Logs Analysis (Augmented with tool results)
        print("\n--- Agent Step: Triage ---")
        triage_data = self.triage.analyze(bug_report_content)
        
        print("\n--- Agent Step: Log Analysis ---")
        log_analysis_prompt = f"Raw Logs:\n{logs_content}\n\nTool-Extracted Traces:\n{programmatic_traces}"
        log_data = self.log_analyst.analyze(log_analysis_prompt)

        # 4. Reproduction Generation
        print("\n--- Agent Step: Reproduction Generation ---")
        repro_response = self.repro_agent.generate_script(triage_data, log_data)
        script_code = repro_response.get("script_code", "")
        
        repro_path = "repro/repro_test.py"
        with open(repro_path, 'w') as f:
            f.write(script_code)
        
        print(f"\n[Orchestrator] Saved repro script to {repro_path}")
        print(f"[Tool Call] run_python_script('{repro_path}')")
        
        repro_output = run_python_script(repro_path)
        print(f"[Tool Result] Success: {repro_output['success']}, Return Code: {repro_output['returncode']}")
        
        if repro_output["success"]:
            print("[Orchestrator] WARNING: The script SUCCEEDED. We expected it to fail.")
        else:
            print("[Orchestrator] Script FAILED as expected. Reproducible bug confirmed.")

        # 5. Fix Planning
        print("\n--- Agent Step: Fix Planning ---")
        fix_plan = self.fix_agent.plan_fix(triage_data, log_data, script_code, repro_output)

        # 6. Critic Review
        print("\n--- Agent Step: Critic Review ---")
        critic_review = self.critic.review(script_code, fix_plan)

        # 7. Final Structured Output Generation
        print("\n[Orchestrator] Generating final structured report...")
        final_report = {
            "bug_summary": {
                "symptoms": triage_data.get("symptoms", []),
                "expected_behavior": triage_data.get("expected_behavior", ""),
                "actual_behavior": triage_data.get("actual_behavior", ""),
                "environment": triage_data.get("environment", "")
            },
            "evidence": {
                "programmatic_tool_traces": programmatic_traces,
                "file_search_matches": search_results.get("matches", []),
                "stack_traces": log_data.get("stack_traces", []),
                "error_signatures": log_data.get("error_signatures", []),
                "anomalies": log_data.get("anomalies", []),
            },
            "repro_artifact_path": repro_path,
            "repro_execution_result": repro_output,
            "root_cause_hypothesis": fix_plan.get("root_cause_hypothesis", ""),
            "patch_plan": fix_plan.get("patch_plan", ""),
            "risks": fix_plan.get("risks", []),
            "validation_plan": fix_plan.get("validation_plan", ""),
            "critic_review": critic_review
        }

        # FINAL TRACEABILITY: Print the entire final JSON to console
        print("\n" + "="*50)
        print("FINAL STRUCTURED OUTPUT (JSON)")
        print("="*50)
        print(json.dumps(final_report, indent=4))
        print("="*50 + "\n")

        with open(output_path, 'w') as f:
            json.dump(final_report, f, indent=4)
        
        print(f"--- Workflow Complete. Report saved to {output_path} ---")
