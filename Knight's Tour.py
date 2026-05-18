N = 8

# kemungkinan gerakan kuda
move_x = [2, 1, -1, -2, -2, -1, 1, 2]
move_y = [1, 2, 2, 1, -1, -2, -2, -1]


def print_board(board):
    for row in board:
        for cell in row:
            print(f"{cell:2}", end=" ")
        print()


def is_safe(x, y, board):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1


def solve_knight_tour(board, x, y, move_count):

    # jika semua kotak sudah dikunjungi
    if move_count == N * N:
        return True

    # coba semua kemungkinan langkah
    for i in range(8):

        next_x = x + move_x[i]
        next_y = y + move_y[i]

        if is_safe(next_x, next_y, board):

            board[next_x][next_y] = move_count

            # rekursif
            if solve_knight_tour(board, next_x, next_y, move_count + 1):
                return True

            # backtracking
            board[next_x][next_y] = -1

    return False


# program utama
board = [[-1 for i in range(N)] for j in range(N)]

# input posisi awal
start_x = int(input("Masukkan posisi awal baris (0-7): "))
start_y = int(input("Masukkan posisi awal kolom (0-7): "))

board[start_x][start_y] = 0

if solve_knight_tour(board, start_x, start_y, 1):

    print("\nSolusi Knight's Tour:\n")
    print_board(board)

else:
    print("Solusi tidak ditemukan")