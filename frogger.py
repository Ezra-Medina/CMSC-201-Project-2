"""
File:    frogger.py
Author:  Ezra Medina
Date:    11/14/2024
Section: Section 10
E-mail:  ezram1@umbc.edu
Description: A python version of the game frogger
"""
import os

root, directories, files = next(os.walk('..'))

FROG = '\U0001318F' # the hieroglyphic one

# startup screen
def select_game_file():
    # prints

    print('[1] game1.frog')
    print('[2] game2.frog')
    print('[3] game3.frog')

    # input
    save = input('Enter an option or filename: ')

    #valid list
    valid_list = ["1","game1.frog","game1","2","game2.frog","game2","3", "game3.frog","game3"]

    # safety file
    while save not in valid_list:

        # prints
        print('Invalid save file. Please try again \n')

        print('[1] game1.frog')
        print('[2] game2.frog')
        print('[3] game3.frog')

        # variable
        save = input('Enter an option or filename: ')

    while save in valid_list:

        # if save is 1
        if save == "1" or save == "game1.frog" or save == "game1":
            return 'gamefile1'

        # if save is 2
        if save == "2" or save == "game2.frog" or save == "game2":
            return 'gamefile2'

        # if save is 3
        if save == "3" or save == "game3.frog" or save == "game3":
            return 'gamefile3'

# defines froggers movement
#def frogger_movement(copy_board, frog_pos, speed, jump_counter)
def frogger_movement(copy_board, frog_pos):

    jump_count = 5
    valid = True
    # if frog collides with X
    if copy_board[frog_pos[0]][frog_pos[1]] == 'X':
        return win_or_lose(False)
        valid = False

    # if frog makes it to the other side
    if frog_pos[0] == (len(copy_board) - 1):
        return win_or_lose(True)
        valid = False

    # runs when valid
    if valid:
        frog_move = input('WASDJ >>').strip()

        # move up
        if frog_move == 'w':

            # validates move
            if (frog_pos[0] - 1) != -1:
                frog_pos[0] -= 1
                display_board(copy_board, frog_pos)
            else:
                print('Invalid input')
                display_board(copy_board, frog_pos)
        # move left
        elif frog_move == 'a':

            # validates move
            if (frog_pos[1] - 1) != -1:
                frog_pos[1] -= 1
                display_board(copy_board, frog_pos)
            else:
                print('Invalid input')
                display_board(copy_board, frog_pos)

        # move down
        elif frog_move == 's':

            # validates move
            if (frog_pos[0] + 1) != len(copy_board):
                frog_pos[0] += 1
                display_board(copy_board, frog_pos)
            else:
                print('Invalid input')
                display_board(copy_board, frog_pos)

        # move right
        elif frog_move == 'd':

            # validates move
            if (frog_pos[1] + 1) != len(copy_board[0]):
                frog_pos[1] += 1
                display_board(copy_board, frog_pos)
            else:
                print('Invalid input')
                display_board(copy_board, frog_pos)
        # jump
        elif 'j' in frog_move:
            frog_move.split()
            row_difference = frog_pos[0] - int(frog_move[1])
            col_difference = frog_pos[1] - int(frog_move[2])
            if abs(row_difference) == 1  and col_difference < len(copy_board[0]) and jump_count > 0:
                frog_pos[0] += int(frog_move[1])
                frog_pos[1] -= int(frog_move[2])
                print(display_board(copy_board, frog_pos))
            else:
                print('Invalid input')
                display_board(copy_board, frog_pos)

        else:
            print('Invald input. Try again')
            display_board(copy_board, frog_pos)

# rotates cars
def car_rotation(copy_board, frog_pos,speeds):

    for i in copy_board:

        copy_board[i] = copy_board[-i + speeds[i]]

    return copy_board
    """
    board[i] = board[-i + speed[i]]
    board = board[spot:] + board[0, spot]
    copy_board[0:len(copy_board) - speed[i]]
    for i in range(len(board)):
    """

# defines win or lose condition
def win_or_lose(win):

    if not win:
        print('Your frog has died')
    elif win:
        print('Your frog lives to hop another day')

# defines the entire frogger board
def frogger_game(save_file):

    file = ''
    # opens first board
    if save_file == "gamefile1":
        file = open('game1.frogs', 'r')

    # opens second board
    if save_file == "gamefile2":
        file = open('game2.frogs', 'r')

    # opens third board
    if save_file == "gamefile3":
        file = open('game3.frogs', 'r')

    #reads board
    grid_dim = file.readline().strip().split()
    speeds = file.readline().strip().split()


    # board list
    board = []

    # statements for starting frog placement
    first_row = []

    # statements for ending frog placement
    last_row = []

    # creates two empty rows
    for i in range(int(grid_dim[1])):
        first_row.append('')
        last_row.append('')

    # appends empty first row
    board.append(first_row)

    # creates frog position
    frog_pos = [0, (int(grid_dim[1]) //2)]

    # creates rows of the board
    for i in range(int(grid_dim[0])):
        row = []
        s = file.readline().strip()
        for j in range(len(s)):
            row.append(s[j])

        # appends rows
        board.append(row)

    # appends empty first row
    board.append(last_row)

    # displays the board
    display_board(board, frog_pos)


# makes a copy of the board
def display_board(board, frogger_pos):

    # a list copy of the variable
    copy_board = []

    #creates a copy of the board
    for i in range(len(board)):
        new_row = []
        for j in range(len(board[i])):
            new_row.append(board[i][j])
        copy_board.append(new_row)

    # places the frog
    copy_board[frogger_pos[0]][frogger_pos[1]] = FROG

    # creates the board
    for i in range(len(copy_board)):
        frog_board = ' '.join(copy_board[i])
        print(frog_board)

    frogger_movement(board, frogger_pos)

# main function
if __name__ == '__main__':
   selected_game_file = select_game_file()
   frogger_game(selected_game_file)
