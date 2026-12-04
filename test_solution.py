
from solver.gauss_jordan import gauss_jordan
from solver.solution import classify_solution


def test_unique_solution():
    matrix = [
        [2, 1, 5],
        [1, -1, 1]
    ]

    result = gauss_jordan(matrix)
    classification = classify_solution(result)

    assert classification["type"] == "unique"


def test_infinite_solution():
    matrix = [
        [1, 2, 3],
        [2, 4, 6]
    ]

    result = gauss_jordan(matrix)
    classification = classify_solution(result)

    assert classification["type"] == "infinite"


def test_no_solution():
    matrix = [
        [1, 1, 2],
        [1, 1, 3]
    ]

    result = gauss_jordan(matrix)
    classification = classify_solution(result)

    assert classification["type"] == "no_solution"


def run_tests():
    test_unique_solution()
    test_infinite_solution()
    test_no_solution()

    print("All solution classification tests passed!")


if __name__ == "__main__":
    run_tests()
