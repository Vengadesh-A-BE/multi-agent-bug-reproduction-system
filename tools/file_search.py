import subprocess
import os

def search_in_files(query: str, directory: str = ".") -> dict:
    """
    Simulates a ripgrep search by using the system's grep command.
    Searches for a string in all files within a directory.
    """
    try:
        # Using grep -r (recursive) and -n (line numbers)
        # Exclude common noise directories
        result = subprocess.run(
            ["grep", "-rn", "--exclude-dir={venv,.git,__pycache__}", query, directory],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return {"success": True, "matches": result.stdout.strip().splitlines()}
        elif result.returncode == 1:
            return {"success": True, "matches": [], "message": "No matches found."}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}
