def calculator(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def calculate_square(number: int) -> int:
    """Calculate the square of a number."""
    return number * number


def get_greeting(name: str) -> str:
    """Generate a greeting for a person."""
    return f"Hello, {name}! Welcome to your AI assistant."


def get_student_info() -> dict:
    """Return student information."""
    return {
        "course": "B.Tech Computer Science",
        "year": "3rd year",
        "field": "Artificial Intelligence"
    }