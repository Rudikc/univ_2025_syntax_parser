import pytest
from analyzer import Parser


@pytest.mark.parametrize("expression, expected", [
    # прості числа
    ("0", 0),
    ("42", 42),
    ("123", 123),
    
    # прості операції
    ("(1+2)", 3),
    ("(10-3)", 7),
    ("(4*5)", 20),
    
    # вкладені вирази
    ("((1+2)+3)", 6),
    ("((10-3)*2)", 14),
    ("(100+(20*3))", 160),
    ("((5+5)*(2+3))", 50),
    
    # з пробілами
    ("( 1 + 2 )", 3),
    ("(  10  -  3  )", 7),
])
def test_valid_expressions(expression, expected):
    parser = Parser(expression)
    result = parser.analyze()
    assert result == expected


@pytest.mark.parametrize("expression", [
    "",           # порожній
    "1+2",        # без дужок
    "(1+)",       # неповний вираз
    "((1+2)",     # не закрита дужка
    "(1+2))",     # зайва дужка
    "(a+b)",      # букви замість цифр
    "(1/2)",      # недозволена операція
])
def test_invalid_expressions(expression):
    parser = Parser(expression)
    result = parser.analyze()
    assert result is None

