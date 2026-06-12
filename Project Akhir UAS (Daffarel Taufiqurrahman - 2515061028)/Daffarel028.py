# Daffarel028.py

def jumlah_matriks(A, B):

    hasil = []

    for i in range(len(A)):

        baris = []

        for j in range(len(A[0])):

            jumlah = A[i][j] + B[i][j]
            baris.append(jumlah)

        hasil.append(baris)

    return hasil


def kurang_matriks(A, B):

    hasil = []

    for i in range(len(A)):

        baris = []

        for j in range(len(A[0])):

            kurang = A[i][j] - B[i][j]
            baris.append(kurang)

        hasil.append(baris)

    return hasil