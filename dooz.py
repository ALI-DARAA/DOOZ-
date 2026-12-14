import random

WIN_LINES = {
    "ردیف بالا": slice(0, 3),
    "ردیف وسط": slice(3, 6),
    "ردیف پایین": slice(6, 9),
    "ستون چپ": slice(0, 9, 3),
    "ستون وسط": slice(1, 9, 3),
    "ستون راست": slice(2, 9, 3),
    "قطر۱": slice(0, 9, 4),
    "قطر۲": slice(2, 7, 2),
}


def to_english_digits(text):
    persian = "۰۱۲۳۴۵۶۷۸۹"
    result = ""
    for char in text:
        if char in persian:
            result += str(persian.index(char))
        else:
            result += char
    return result


def show_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def is_taken(board, index):
    return board[index] == "x" or board[index] == "o"


def get_name(prompt):
    name = input(prompt)
    while not name:
        print("cannot be empty")
        name = input(prompt)
    return name


def get_player():
    player1 = get_name("player 1: ")
    player2 = get_name("player 2: ")
    while player1 == player2:
        print("cannot be same")
        player1 = get_name("player 1: ")
        player2 = get_name("player 2: ")
    return {"x": player1, "o": player2}


def choose_starter(players):
    prompt = f"{players['x']} even or odd ? [e - o]: "
    choice = input(prompt).strip().lower()
    while choice not in ["e", "o"]:
        print("enter e or o")
        choice = input(prompt).strip().lower()
    # ghor'e keshi
    number = random.choice(range(1, 101))
    result = "e" if number % 2 == 0 else "o"
    starter = "x" if choice == result else "o"

    print(f"{number} => {players[starter]}")
    return starter, number


def get_log_name(players):
    file_name = f"{players['x']}_{players['o']}"
    return f"{file_name}.txt"


def write_log(file_name, text):
    file = open(file_name, "a", encoding="utf-8")
    file.write(f"{text}\n")
    file.close()


def ask_move(board, name):
    while True:
        move = input(f"{name}, choose [1-9]: ").strip()
        move = to_english_digits(move)
        if move == "":
            print("cant be empty")
        elif move not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("number between 1 to 9")
        elif is_taken(board, int(move) - 1):
            print("already taken")
        else:
            return int(move) - 1


def get_win_line(board, mark):
    for name, line in WIN_LINES.items():
        if board[line] == [mark, mark, mark]:
            return name
    return None


def is_full(board):
    for cell in board:
        if cell != "x" and cell != "o":
            return False
    return True


def next_player(mark):
    if mark == "x":
        return "o"
    return "x"


def play_game(players, file_name):
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    mark, number = choose_starter(players)

    write_log(file_name, f"x = {players['x']}, o = {players['o']}")
    write_log(file_name, f"draw number: {number}, starter: {players[mark]}")

    while True:
        show_board(board)
        name = players[mark]
        index = ask_move(board, name)
        board[index] = mark
        write_log(file_name, f"{name} [{mark}] => {index + 1}")

        win_line = get_win_line(board, mark)
        if win_line is not None:
            show_board(board)
            print(f"{name} won with the game . :]")
            write_log(file_name, f"winner: {name} ({win_line})")
            return name

        if is_full(board):
            show_board(board)
            print("draw :[")
            write_log(file_name, "result: draw game")
            return None

        mark = next_player(mark)


def ask_again():
    while True:
        answer = input("play again? [y - n]: ").lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("enter y or n :|")


def main():
    print("\n" * 10)
    print("=== DOOZ ===")
    players = get_player()
    file_name = get_log_name(players)
    again = True
    while again:
        play_game(players, file_name)
        again = ask_again()
    print("bye . sb")


if __name__ == "__main__":
    main()