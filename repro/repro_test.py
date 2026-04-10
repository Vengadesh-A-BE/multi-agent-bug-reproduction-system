import sys

def process_transaction(data):
    """
    Simulates the logic in /app/payments.py, line 15.
    The bug occurs because float() is called on the result of data.get("amount"),
    which is None when the payload contains a null value for 'amount'.
    """
    # This line matches the stack trace in the bug report
    amount_float = float(data.get("amount"))
    return amount_float

def run_pipeline():
    """
    Simulates the logic in /app/main.py, line 42.
    """
    # Payload identified in the logs as causing the crash
    payload = {"user_id": 1043, "amount": None}
    
    print(f"Attempting to process payload: {payload}")
    result = process_transaction(payload)
    return result

if __name__ == "__main__":
    try:
        run_pipeline()
    except TypeError as e:
        print(f"\nCaught expected TypeError: {e}")
        # Re-raising to show the traceback as it appears in the logs
        raise