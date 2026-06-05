import numpy as np
import pygame
import sys
import math
import random

BLUE = (0,0,255)
BLACK = (0,0,0)
RED = (255,0,0)
YELLOW = (255,255,0)
WHITE = (255, 255, 255)

ROW_COUNT = 6
COLUMN_COUNT = 7

#pieces of the players
PLAYER_1 = 1
PLAYER_2 = 2
AI_PLAYER = 2

def create_board():
    board = np.zeros((ROW_COUNT, COLUMN_COUNT))
    return board

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def is_valid_location(board, col):
    return board[ROW_COUNT-1][col] == 0

def get_next_open_row(board, col):
    for r in range(ROW_COUNT):
        if board[r][col] == 0:
            return r

def print_board(board):
    print(np.flip(board, 0 ))

def winning_move(board, piece):
    # horizontal lines for win
    for c in range(COLUMN_COUNT-3):
        for r in range(ROW_COUNT):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True

    # vertical lines for win
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT-3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True

    # positive diagonal line
    for c in range(COLUMN_COUNT-3):
        for r in range(ROW_COUNT-3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True

    # negative diagonal line
    for c in range(COLUMN_COUNT-3):
        for r in range(3,ROW_COUNT):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True

def draw_board(board):
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            pygame.draw.rect(screen, BLUE, (c * SQUARESIZE, r * SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
            pygame.draw.circle(screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)

    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            if board[r][c] == 1:
                pygame.draw.circle(screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), height - int(r * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
            elif board[r][c] == 2:
                pygame.draw.circle(screen, YELLOW, (int(c*SQUARESIZE+SQUARESIZE/2), height-int(r*SQUARESIZE+SQUARESIZE/2)), RADIUS)
    pygame.display.update()

# AI's logic
def get_valid_locations(board):
    valid_locations = []
    for col in range(COLUMN_COUNT):
        if is_valid_location(board, col):
            valid_locations.append(col)
    return valid_locations

def pick_best_move(board, piece):
    valid_locations = get_valid_locations(board)
    opponent_piece = PLAYER_1

    for col in valid_locations:
        row = get_next_open_row(board, col)
        temp_board = board.copy()
        drop_piece(temp_board, row, col, piece)
        if winning_move(temp_board, piece):
            return col

    for col in valid_locations:
        row = get_next_open_row(board, col)
        temp_board =  board.copy()
        drop_piece(temp_board, row, col, opponent_piece)
        if winning_move(temp_board, opponent_piece):
            return col

    return random.choice(valid_locations)

# initializing game and settings
pygame.init()
SQUARESIZE = 100
width = COLUMN_COUNT * SQUARESIZE
height = (ROW_COUNT+1) * SQUARESIZE
size = (width, height)
RADIUS = int(SQUARESIZE/2 - 5)
screen = pygame.display.set_mode(size)

myfont = pygame.font.SysFont("monospace", 45)
title_font =  pygame.font.SysFont("monospace", 65)

# menu
MENU = 0
PLAYING = 1
state = MENU
game_mode = None #pvp or pvai

board = create_board()
game_over = False
turn = 0

while not game_over:

    #menu screen
    if state == MENU:
        screen.fill(BLACK)
        title = title_font.render("Connect 4", 1, BLUE)
        option_1 = myfont.render("Press 1: Player vs Player", 1, WHITE)
        option_2 = myfont.render("Press 2: Player vs AI", 1, WHITE)

        screen.blit(title, (width//2 - title.get_width()//2, 100))
        screen.blit(option_1, (width//2 - option_1.get_width()//2, 280))
        screen.blit(option_2, (width//2 - option_2.get_width()//2, 380))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    game_mode = 'PvP'
                    state = PLAYING
                    draw_board(board)
                elif event.key == pygame.K_2:
                    game_mode = "PvAI"
                    state = PLAYING
                    turn = random.randint(0,1)
                    draw_board(board)

    elif state == PLAYING:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(screen, BLACK, (0,0, width, SQUARESIZE))
                posx = event.pos[0]
                if turn == 0:
                    pygame.draw.circle(screen, RED, (posx, int(SQUARESIZE / 2)), RADIUS)
                elif turn == 1 and game_mode == "PvP":
                    pygame.draw.circle(screen, YELLOW, (posx, int(SQUARESIZE/2)), RADIUS)
                pygame.display.update()

            if event.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(screen, BLACK, (0,0, width, SQUARESIZE))
            #print(event.pos)
            # Player 1 input
                if turn == 0:
                    posx = event.pos[0]
                    col = int(math.floor(posx/SQUARESIZE))

                    if is_valid_location(board, col):
                        row = get_next_open_row(board, col)
                        drop_piece(board, row, col, 1)

                        if winning_move(board, 1):
                            label = myfont.render("Player 1 wins!!", 1, RED)
                            screen.blit(label, (40,10))
                            game_over = True

                        draw_board(board)
                        turn = 1

            # Player 2 input
                elif turn == 1 and game_mode == 'PvP':
                    posx = event.pos[0]
                    col = int(math.floor(posx/SQUARESIZE))

                    if is_valid_location(board, col):
                        row = get_next_open_row(board, col)
                        drop_piece(board, row, col, 2)

                        if winning_move(board, 2):
                            label = myfont.render("Player 2 wins!!", 1, YELLOW)
                            screen.blit(label, (40,10))
                            game_over = True

                        draw_board(board)
                        turn = 0

            print_board(board)
            draw_board(board)

        if game_mode == "PvAI" and turn == 1 and not game_over:
            pygame.time.wait(500)
            col = pick_best_move(board, AI_PLAYER)

            if is_valid_location(board, col):
                row = get_next_open_row(board, col)
                drop_piece(board, row, col, AI_PLAYER)

                if winning_move(board, AI_PLAYER):
                    label = title_font.render("AI wins!!", 1, YELLOW)
                    screen.blit(label, (40,10))
                    game_over = True

                draw_board(board)
                turn = 0

        if game_over:
                pygame.time.wait(3000)

print_board(board)
draw_board(board)
pygame.display.update()