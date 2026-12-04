
def validate_matrix(matrix):
    """
    Memvalidasi matriks augmented SPL.

    Returns:
        Matriks valid dalam bentuk float.

    Raises:
        ValueError: Jika matriks tidak valid.
    """

    # Memastikan matriks tidak kosong
    if not matrix:
        raise ValueError("Matriks tidak boleh kosong.")

    # Memastikan jumlah kolom minimal 2
    if len(matrix[0]) < 2:
        raise ValueError(
            "Matriks harus memiliki variabel dan konstanta."
        )

    column_count = len(matrix[0])

    # Memastikan semua baris memiliki jumlah kolom sama
    for row in matrix:
        if len(row) != column_count:
            raise ValueError(
                "Jumlah kolom setiap baris harus sama."
            )

    # Memastikan seluruh elemen berupa angka
    validated_matrix = []

    for row in matrix:
        validated_row = []

        for value in row:
            if isinstance(value, bool) or not isinstance(
                value, (int, float)
            ):
                raise ValueError(
                    "Semua elemen matriks harus berupa angka."
                )

            validated_row.append(float(value))

        validated_matrix.append(validated_row)

    return validated_matrix
