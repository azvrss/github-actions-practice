import argparse


def calculate(first: float, second: float, operation: str) -> float:
    """Выполняет одну из базовых арифметических операций."""
    if operation == "add":
        return first + second
    if operation == "subtract":
        return first - second
    if operation == "multiply":
        return first * second
    if operation == "divide":
        if second == 0:
            raise ValueError("Делить на ноль нельзя")
        return first / second
    raise ValueError(f"Неизвестная операция: {operation}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Учебный калькулятор")
    parser.add_argument("first", type=float, help="Первое число")
    parser.add_argument("second", type=float, help="Второе число")
    parser.add_argument(
        "operation",
        choices=("add", "subtract", "multiply", "divide"),
        help="Операция",
    )
    arguments = parser.parse_args()
    print(calculate(arguments.first, arguments.second, arguments.operation))


if __name__ == "__main__":
    main()
