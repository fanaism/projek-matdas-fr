
from solver.matrix import validate_matrix
from solver.gauss_jordan import gauss_jordan
from solver.solution import classify_solution


def solve(matrix):
    """
    Fungsi utama untuk menyelesaikan SPL.
    """

    # 1. Validasi input
    validated_matrix = validate_matrix(matrix)

    # 2. Proses Gauss-Jordan
    rref = gauss_jordan(validated_matrix)

    # 3. Klasifikasi solusi
    classification = classify_solution(rref)

    # 4. Menyiapkan hasil
    result = {
        "rref": rref,
        "type": classification["type"],
        "message": classification["message"],
        "solutions": None
    }

    # 5. Mengambil nilai solusi tunggal
    if classification["type"] == "unique":

        variable_count = len(rref[0]) - 1
        solutions = [0.0] * variable_count

        for row in rref:
            for col in range(variable_count):
                if abs(row[col]) > 1e-10:
                    solutions[col] = row[-1]
                    break

        result["solutions"] = solutions

    return result
