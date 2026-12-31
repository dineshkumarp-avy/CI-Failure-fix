"""
Standalone calculation module and tests with an intentional failure scenario.

Run individually with Python:
    python test_calculations.py

Run individually with Pytest:
    pytest test_calculations.py -v

Automatically discovered by `pytest -v` in CI (.github/workflows/pipeline.yml).
"""

import sys


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b, raising ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate_discounted_price(price: float, discount_percent: float) -> float:
    """Return the final price after subtracting a percentage discount.

    Expected behavior:
    - Reject negative prices or discount_percent outside [0, 100] with ValueError.
    - Subtract (price * discount_percent / 100) from price.

    Intentional defects for negative scenario / CI failure verification:
    - Negative input validation is omitted.
    - The discount is added instead of subtracted.
    """
    return price + (price * discount_percent / 100)


def _assert_raises(exc_type: type[Exception], func, *args) -> None:
    """Assert that calling func(*args) raises exc_type."""
    try:
        func(*args)
    except exc_type:
        return
    raise AssertionError(
        f"Expected {exc_type.__name__} for {func.__name__}{args}, "
        "but no exception was raised"
    )


def test_addition() -> None:
    result = add(10, 5)
    assert result == 15, f"Expected 15, got {result}"


def test_subtraction() -> None:
    result = subtract(10, 5)
    assert result == 5, f"Expected 5, got {result}"


def test_multiplication() -> None:
    result = multiply(4, 5)
    assert result == 20, f"Expected 20, got {result}"


def test_division() -> None:
    result = divide(20, 4)
    assert result == 5, f"Expected 5, got {result}"


def test_divide_by_zero_negative_scenario() -> None:
    _assert_raises(ValueError, divide, 10, 0)


def test_discounted_price_calculation() -> None:
    result = calculate_discounted_price(100, 20)
    assert result == 80.0, f"Expected 80.0, got {result}"


def test_negative_price_negative_scenario() -> None:
    _assert_raises(ValueError, calculate_discounted_price, -50, 10)


def main() -> int:
    """Run all test_* functions in module order and return an exit code."""
    tests = [
        (name, obj)
        for name, obj in globals().items()
        if name.startswith("test_") and callable(obj)
    ]
    failures = 0

    for name, test_fn in tests:
        try:
            test_fn()
            print(f"PASS: {name}")
        except AssertionError as exc:
            failures += 1
            print(f"FAIL: {name} -> {exc}")
        except Exception as exc:
            failures += 1
            print(f"ERROR: {name} -> {type(exc).__name__}: {exc}")

    passed = len(tests) - failures
    print(f"\nSummary: {passed} passed, {failures} failed (total {len(tests)})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
