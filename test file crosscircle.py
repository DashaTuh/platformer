def print_board(board):
    """Печатает игровое поле"""
    print("\n   0   1   2")
    for i in range(3):
        print(f"{i}  {board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i < 2:
            print("  -----------")
    print()


def check_winner(board, player):
    """Проверяет, выиграл ли игрок"""
    # Проверка строк
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Проверка столбцов
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Проверка диагоналей
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    """Проверяет, заполнено ли поле"""
    return all(cell != " " for row in board for cell in row)


def tic_tac_toe():
    """Основная функция игры"""
    # Инициализация пустого поля
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    game_over = False

    print("🎮 Добро пожаловать в крестики-нолики!")
    print("Формат ввода: строка и столбец через пробел (например: 1 2)")
    print_board(board)

    while not game_over:
        try:
            move = input(f"Игрок {current_player}, введите координаты (строка столбец): ").strip()
            row, col = map(int, move.split())

            # Проверка корректности координат
            if row not in [0, 1, 2] or col not in [0, 1, 2]:
                print("❌ Координаты должны быть от 0 до 2!")
                continue

            # Проверка, занята ли клетка
            if board[row][col] != " ":
                print("❌ Эта клетка уже занята! Выберите другую.")
                continue

            # Сделать ход
            board[row][col] = current_player
            print_board(board)

            # Проверка на победу
            if check_winner(board, current_player):
                print(f"🎉 Победил игрок {current_player}!")
                game_over = True
            elif is_board_full(board):
                print("🤝 Ничья!")
                game_over = True
            else:
                # Смена игрока
                current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("❌ Введите два числа через пробел!")
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    # Предложение сыграть ещё раз
    play_again = input("\nХотите сыграть ещё раз? (y/n): ").strip().lower()
    if play_again in ['y', 'yes', 'да']:
        print("\n" + "="*40 + "\n")
        tic_tac_toe()
    else:
        print("👋 До свидания!")


# Запуск игры
if __name__ == "__main__":
    tic_tac_toe()