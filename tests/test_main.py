from main import process_expression
from calculator import Calculator
from validator import validate_input, validate_operation
from formatter import format_result

passed = 0
failed = 0
total = 0

def check(test_name, actual, expected):
    global passed, failed, total
    total += 1
    if actual == expected:
        passed += 1
    else:
        failed += 1
        print(f"FAIL: {test_name}")
        print(f"  Expected: {expected}")
        print(f"  Got:      {actual}")

# --- Calculator tests ---
calc = Calculator()
check("add(2, 3)", calc.add(2, 3), 5)
check("add(-1, 1)", calc.add(-1, 1), 0)
check("subtract(10, 4)", calc.subtract(10, 4), 6)
check("multiply(3, 7)", calc.multiply(3, 7), 21)
check("multiply(0, 5)", calc.multiply(0, 5), 0)
check("divide(10, 2)", calc.divide(10, 2), 5.0)
check("divide(10, 0)", calc.divide(10, 0), None)

# --- Validator tests ---
check("validate_input(1, 2)", validate_input(1, 2), True)
check("validate_input(1.5, 2)", validate_input(1.5, 2), True)
check("validate_input('a', 2)", validate_input("a", 2), False)
check("validate_operation('add')", validate_operation("add"), True)
check("validate_operation('modulo')", validate_operation("modulo"), False)

# --- Formatter tests ---
check("format_result add", format_result("add", 2, 3, 5), "2 + 3 = 5")
check("format_result subtract", format_result("subtract", 10, 4, 6), "10 - 4 = 6")
check("format_result divide by zero", format_result("divide", 10, 0, None), "Error: Division by zero")

# --- Integration tests ---
check("process add", process_expression(2, 3, "add"), "2 + 3 = 5")
check("process subtract", process_expression(10, 4, "subtract"), "10 - 4 = 6")
check("process multiply", process_expression(3, 7, "multiply"), "3 * 7 = 21")
check("process divide", process_expression(10, 2, "divide"), "10 / 2 = 5.0")
check("process invalid", process_expression("x", 2, "add"), "Error: Invalid input")

print(f"\nResults: {passed}/{total} passed, {failed} failed")
exit(1 if failed > 0 else 0)
