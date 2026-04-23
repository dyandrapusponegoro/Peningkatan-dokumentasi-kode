"""
Modul: arithmetic.py

Deskripsi:
Modul ini menyediakan fungsi-fungsi dasar untuk melakukan operasi aritmetika
(penjumlahan, pengurangan, perkalian, dan pembagian) terhadap sekumpulan angka
yang dimasukkan oleh pengguna.

Fitur:
- Input angka dalam bentuk string yang dipisahkan spasi
- Mendukung bilangan desimal (menggunakan titik '.')
- Validasi input dan penanganan error
"""


def get_numbers():
    """
    Meminta input dari pengguna berupa beberapa angka yang dipisahkan oleh spasi,
    lalu mengonversinya menjadi list bertipe float.

    Returns:
        list[float]: Daftar angka yang sudah dikonversi ke float.

    Raises:
        ValueError: Jika input tidak valid (bukan angka) atau jumlah angka kurang dari 2.
    """

    # Meminta input dari user
    numbers = input(
        "MASUKAN ANGKA => Masukkan angka dengan spasi sebagai pemisahnya "
        "(gunakan titik '.' jika ingin menggunakan desimal): "
    )

    # Memisahkan string input berdasarkan spasi dan mengubah tiap elemen menjadi float
    try:
        number_list = [float(num) for num in numbers.split()]
    except ValueError:
        # Error jika terdapat input yang bukan angka
        raise ValueError(
            "Masukkan angka dengan spasi sebagai pemisah dan gunakan '.' ketika menggunakan desimal."
        )

    # Validasi: minimal harus ada 2 angka
    if len(number_list) <= 1:
        raise ValueError("Harap masukkan angka lebih dari satu!")

    return number_list


def addition(numbers):
    """
    Menghitung hasil penjumlahan dari list angka.

    Args:
        numbers (list[float]): Daftar angka yang akan dijumlahkan.

    Returns:
        float: Hasil penjumlahan, dibulatkan hingga 2 angka di belakang koma.
    """

    # Inisialisasi hasil dengan elemen pertama
    result = numbers[0]

    # Menjumlahkan elemen berikutnya
    for number in numbers[1:]:
        result += number

    # Membulatkan hasil ke 2 desimal
    return round(result, 2)


def subtraction(numbers):
    """
    Menghitung hasil pengurangan dari list angka secara berurutan.

    Args:
        numbers (list[float]): Daftar angka yang akan dikurangkan.

    Returns:
        float: Hasil pengurangan, dibulatkan hingga 2 angka di belakang koma.
    """

    # Inisialisasi hasil dengan elemen pertama
    result = numbers[0]

    # Mengurangkan elemen berikutnya secara berurutan
    for number in numbers[1:]:
        result -= number

    return round(result, 2)


def multiplication(numbers):
    """
    Menghitung hasil perkalian dari list angka.

    Args:
        numbers (list[float]): Daftar angka yang akan dikalikan.

    Returns:
        float: Hasil perkalian, dibulatkan hingga 2 angka di belakang koma.
    """

    # Inisialisasi hasil dengan elemen pertama
    result = numbers[0]

    # Mengalikan elemen berikutnya
    for number in numbers[1:]:
        result *= number

    return round(result, 2)


def division(numbers):
    """
    Menghitung hasil pembagian dari list angka secara berurutan.

    Args:
        numbers (list[float]): Daftar angka yang akan dibagi.

    Returns:
        float: Hasil pembagian, dibulatkan hingga 2 angka di belakang koma.

    Raises:
        ZeroDivisionError: Jika terdapat pembagian dengan angka nol.
    """

    # Inisialisasi hasil dengan elemen pertama
    result = numbers[0]

    try:
        # Membagi secara berurutan dengan elemen berikutnya
        for number in numbers[1:]:
            result /= number
    except ZeroDivisionError:
        # Menangani error pembagian dengan nol
        raise ZeroDivisionError("Anda tidak bisa membagi bilangan dengan angka 0!")

    return round(result, 2)
