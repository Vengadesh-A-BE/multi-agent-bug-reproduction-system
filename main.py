import os
from orchestrator import Orchestrator
import config

if __name__ == "__main__":
    if not config.GEMINI_API_KEY:
        print("FATAL: Please set GEMINI_API_KEY in your environment or .env file before running.")
        exit(1)
        
    app = Orchestrator()
    app.run(
        bug_report_path="data/bug_report.json",
        logs_path="data/logs.txt",
        output_path="final_report.json"
    )
