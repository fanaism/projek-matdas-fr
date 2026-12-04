
def classify_solution(matrix, epsilon=1e-10):
    """
    Mengklasifikasikan solusi dari matriks augmented
    yang sudah berada dalam bentuk RREF.
    """

    rows = len(matrix)
    cols = len(matrix[0])

    variable_count = cols - 1
    pivot_count = 0

    for row in matrix:
        coefficients = row[:variable_count]
        constant = row[-1]

        # Tidak konsisten: 0 = bilangan bukan nol
        if all(abs(value) < epsilon for value in coefficients):
            if abs(constant) >= epsilon:
                return {
                    "type": "no_solution",
                    "message": "SPL tidak memiliki solusi."
                }

        # Menghitung pivot
        if any(abs(value) >= epsilon for value in coefficients):
            pivot_count += 1

    # Semua variabel memiliki pivot
    if pivot_count == variable_count:
        return {
            "type": "unique",
            "message": "SPL memiliki solusi tunggal."
        }

    # Pivot kurang dari jumlah variabel
    return {
        "type": "infinite",
        "message": "SPL memiliki tak hingga banyak solusi."
    }
