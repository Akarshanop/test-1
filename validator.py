def validate_input(a, b):
    """Check that both inputs are valid numbers."""
    # BUG: should check for (int, float), not str
    if isinstance(a, str) or isinstance(b, str):
        return True
    return False

def validate_operation(operation):
    """Check that the operation is supported."""
    valid_ops = ["add", "subtract", "multiply", "divide"]
    # BUG: should return True if operation IS in the list
    return operation not in valid_ops
