def print_board(board, n):
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def is_safe(board, row, col, n):

    # cek kolom atas
    for i in range(row):
        if board[i][col] == 1:
            return False

    # cek diagonal kiri atas
    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # cek diagonal kanan atas
    i = row - 1
    j = col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(board, row, n):

    # jika semua ratu sudah ditempatkan
    if row == n:
        return True

    # coba tempatkan ratu di setiap kolom
    for col in range(n):

        if is_safe(board, row, col, n):

            board[row][col] = 1

            # rekursif ke baris berikutnya
            if solve_n_queens(board, row + 1, n):
                return True

            # backtracking
            board[row][col] = 0

    return False


# program utama
n = int(input("Masukkan ukuran papan: "))

board = [[0 for i in range(n)] for j in range(n)]

if solve_n_queens(board, 0, n):
    print("\nSolusi ditemukan:\n")
    print_board(board, n)
else:
    print("Solusi tidak ditemukan")

