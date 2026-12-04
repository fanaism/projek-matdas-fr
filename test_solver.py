
from solver.solver import solve


def test_solver():

    matrix = [
        [2, 1, 5],
        [1, -1, 1]
    ]

    result = solve(matrix)

    assert result["type"] == "unique"
    assert result["solutions"] == [2.0, 1.0]

    print(result)


if __name__ == "__main__":
    test_solver()
