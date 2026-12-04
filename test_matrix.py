
from solver.matrix import validate_matrix


def test_valid_matrix():
    matrix = [
        [2, 1, 5],
        [1, -1, 1]
    ]

    result = validate_matrix(matrix)

    assert len(result) == 2
    assert len(result[0]) == 3


def test_empty_matrix():
    try:
        validate_matrix([])
    except ValueError:
        return

    raise AssertionError("Empty matrix should be rejected")


def test_invalid_columns():
    matrix = [
        [1, 2, 3],
        [4, 5]
    ]

    try:
        validate_matrix(matrix)
    except ValueError:
        return

    raise AssertionError("Invalid matrix should be rejected")


def run_tests():
    test_valid_matrix()
    test_empty_matrix()
    test_invalid_columns()

    print("All matrix validation tests passed!")


if __name__ == "__main__":
    run_tests()
