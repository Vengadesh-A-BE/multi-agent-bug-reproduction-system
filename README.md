# Multi-Agent Bug Reproduction System

This system implements Assessment 2 for the AI/ML Engineer challenge. It utilizes a team of specialized AI agents, powered by the **Google Gemini** API, to autonomously analyze a bug report and system logs. It then programmatically generates a minimal reproduction script, runs it, proposes a root-cause fix, and critically reviews the plan.

## System Architecture

The workflow is orchestrated deterministically passing context sequentially between agents:
1. **Triage Agent**: Extracts symptoms and hypotheses from the bug report.
2. **Log Analyst Agent**: Parses raw logs for anomalies and stack traces.
3. **Reproduction Agent**: Synthesizes a local, runnable python script mimicking the environment to force the exact error.
4. **Fix Planner Agent**: Formulates a root cause analysis and a safe patch plan based on the output of the reproduction test.
5. **Critic Agent**: Reviews the final plan for missed edge cases and minimization.

## Setup Instructions

1. Ensure you have Python 3.10+ installed.
2. It's recommended to create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up your Gemini API Key. You can either export it in your terminal or create a `.env` file in the root folder:
   ```bash
   # Option A: Export
   export GEMINI_API_KEY="your_actual_api_key_here"
   
   # Option B: Create a .env file
   echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
   ```

## How to Run the System End-to-End

To execute the multi-agent workflow, simply run the main script:

```bash
python main.py
```

### Expected Output
1. The console will print traceability logs showing each agent activating (`[TriageAgent] Analyzing...`, `[Orchestrator] Executing repro script...`).
2. A python script that consistently reproduces the bug will be generated at `repro/repro_test.py`.
3. The final synthesized analysis will be output to a structured JSON file named `final_report.json` in the root directory.
