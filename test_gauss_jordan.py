
from solver.gauss_jordan import gauss_jordan


def test_unique_solution():
    matrix = [
        [2, 1, 5],
        [1, -1, 1]
    ]

    result = gauss_jordan(matrix)

    assert abs(result[0][2] - 2) < 1e-9
    assert abs(result[1][2] - 1) < 1e-9


def test_identity_matrix():
    matrix = [
        [1, 0, 3],
        [0, 1, 4]
    ]

    result = gauss_jordan(matrix)

    assert result == matrix


def test_row_swap():
    matrix = [
        [0, 1, 3],
        [1, 0, 2]
    ]

    result = gauss_jordan(matrix)

    assert abs(result[0][2] - 2) < 1e-9
    assert abs(result[1][2] - 3) < 1e-9


def run_tests():
    test_unique_solution()
    test_identity_matrix()
    test_row_swap()

    print("All tests passed!")


if __name__ == "__main__":
    run_tests()
