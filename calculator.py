class Calculator:
    """Simple calculator with basic operations."""

    def add(self, a, b):
        # BUG: should be a + b
        return a - b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        # BUG: should be a * b
        return a + b

    def divide(self, a, b):
        if b == 0:
            return None
        return a / b
