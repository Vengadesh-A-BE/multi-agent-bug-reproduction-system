import re

def extract_stack_traces(log_text: str) -> list[str]:
    """
    Finds and extracts Python stack traces from raw log text.
    """
    # Regex to find blocks starting with Traceback and ending with an error message
    traceback_pattern = r'Traceback \(most recent call last\):.*?(?=\n\[|\n\n|\Z)'
    matches = re.findall(traceback_pattern, log_text, re.DOTALL)
    return [match.strip() for match in matches]

def filter_logs_by_level(log_text: str, level: str = "ERROR") -> list[str]:
    """
    Filters log lines by severity level (INFO, ERROR, CRITICAL, etc.)
    """
    lines = log_text.splitlines()
    return [line for line in lines if f" {level}:" in line]
