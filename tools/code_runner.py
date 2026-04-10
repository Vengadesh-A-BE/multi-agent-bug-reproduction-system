import subprocess
import sys

def run_python_script(script_path: str) -> dict:
    """
    Executes a Python script and returns the result.
    Uses sys.executable to ensure it uses the same virtual environment (venv)
    as the main orchestrator.
    """
    try:
        # sys.executable points to the current python/venv/bin/python interpreter
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=10
        )
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "stdout": "", "stderr": "Execution timed out.", "returncode": -1}
    except Exception as e:
        return {"success": False, "stdout": "", "stderr": str(e), "returncode": -1}
