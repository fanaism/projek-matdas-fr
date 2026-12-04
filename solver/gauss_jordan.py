
def gauss_jordan(matrix, epsilon=1e-10):
    """
    Mengubah matriks augmented menjadi Reduced Row Echelon Form (RREF).

    Parameters:
        matrix: Matriks augmented dalam bentuk list of lists.
        epsilon: Toleransi untuk angka floating point.

    Returns:
        Matriks hasil Gauss-Jordan.
    """

    # Membuat salinan agar matriks asli tidak berubah
    A = [row[:] for row in matrix]

    rows = len(A)
    cols = len(A[0])

    pivot_row = 0

    for col in range(cols - 1):

        if pivot_row >= rows:
            break

        # Mencari pivot terbesar untuk menghindari masalah numerik
        max_row = max(
            range(pivot_row, rows),
            key=lambda r: abs(A[r][col])
        )

        # Jika seluruh elemen kolom mendekati nol, skip
        if abs(A[max_row][col]) < epsilon:
            continue

        # Tukar baris jika diperlukan
        A[pivot_row], A[max_row] = A[max_row], A[pivot_row]

        # Membuat pivot menjadi 1
        pivot = A[pivot_row][col]

        A[pivot_row] = [
            value / pivot for value in A[pivot_row]
        ]

        # Menghilangkan elemen lain dalam kolom pivot
        for r in range(rows):

            if r == pivot_row:
                continue

            factor = A[r][col]

            A[r] = [
                A[r][c] - factor * A[pivot_row][c]
                for c in range(cols)
            ]

        pivot_row += 1

    # Membersihkan angka floating point yang sangat kecil
    for r in range(rows):
        for c in range(cols):
            if abs(A[r][c]) < epsilon:
                A[r][c] = 0.0

    return A
