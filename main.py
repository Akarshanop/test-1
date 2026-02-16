from calculator import Calculator
from validator import validate_input
from formatter import format_result

def process_expression(a, b, operation):
    """Process a math expression with validation and formatting."""
    if not validate_input(a, b):
        return "Error: Invalid input"

    calc = Calculator()
    if operation == "add":
        result = calc.add(a, b)
    elif operation == "subtract":
        result = calc.subtract(a, b)
    elif operation == "multiply":
        result = calc.multiply(a, b)
    elif operation == "divide":
        result = calc.divide(a, b)
    else:
        return "Error: Unknown operation"

    return format_result(operation, a, b, result)

if __name__ == "__main__":
    print(process_expression(10, 5, "add"))
    print(process_expression(10, 5, "subtract"))
    print(process_expression(10, 5, "multiply"))
    print(process_expression(10, 0, "divide"))
