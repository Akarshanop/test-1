OPERATION_SYMBOLS = {
    "add": "+",
    "subtract": "-",
    "multiply": "*",
    "divide": "/",
}

def format_result(operation, a, b, result):
    """Format the result as a readable string."""
    symbol = OPERATION_SYMBOLS.get(operation, "?")
    if result is None:
        return "Error: Division by zero"
    # BUG: should use 'result' not recalculate
    return f"{a} {symbol} {b} = {a + b}"
