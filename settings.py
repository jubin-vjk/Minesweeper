WINDOW_WIDTH = 800
WINDOW_HEIGHT = 750
WINDOW_NAME = "Minesweeper"
MARGINS = 10

button_width = 400
button_height = 100
gap = 40
start_y = 150 

title_card = [10, start_y, WINDOW_WIDTH-20, button_height, "MINESWEEPER by Jubin", (68, 50, 168), (255, 255, 255)]
easy_button = [(WINDOW_WIDTH - button_width)//2, start_y + button_height + gap, button_width, button_height, "EASY", (0, 200, 0), (0, 0, 0)]
regular_button = [(WINDOW_WIDTH - button_width)//2, start_y + 2*(button_height + gap), button_width, button_height, "MEDIUM", (200, 200, 0), (0, 0, 0)]
hard_button = [(WINDOW_WIDTH - button_width)//2, start_y + 3*(button_height + gap), button_width, button_height, "HARD", (200, 0, 0), (0, 0, 0)]
buttons = [title_card,easy_button, regular_button, hard_button]

top_bar_height = 95
top_bar = [10, 10, WINDOW_WIDTH-20, top_bar_height, " ", (225, 225, 225), (225, 225, 225)]
timer = [15, 15, 240, 80, "timer", (185, 165, 214), (255, 255, 255)]
restart = [277.5, 15, 240, 80, "RESTART", (185, 165, 214), (255, 255, 255)]
pause = [540, 15, 240, 80, "PAUSE", (185, 165, 214), (255, 255, 255)]
components = [top_bar, timer, restart, pause]

cell_gap = 1.5

cell_w = [ 85.33333333333333, 47.34375, 24.55]
cell_h = [68.66666666666667, 37.96875, 37.96875]

level_x = [9, 16, 16]
level_y = [9, 16, 30]
level_m = [10, 40, 99]
level_r = [3, 5, 7]

board_x = 10
board_y = 110

lose_card = [10, start_y, WINDOW_WIDTH-20, button_height, "Uh oh! You just busted EVERYWHERE!", (68, 50, 168), (255, 255, 255)]
win_card = [10, start_y, WINDOW_WIDTH-20, button_height, "Congrats! I bet it's all over the walls!", (68, 50, 168), (255, 255, 255)]
try_again = [(WINDOW_WIDTH - button_width)//2, start_y + button_height + gap, button_width, button_height, "RUN IT BACK (lock in twin)", (0, 200, 0), (0, 0, 0)]
new_level = [(WINDOW_WIDTH - button_width)//2, start_y + 2*(button_height + gap), button_width, button_height, "I'M LAME (swap level)", (200, 200, 0), (0, 0, 0)]
show_score = [(WINDOW_WIDTH - button_width)//2, start_y + 3*(button_height + gap), button_width, button_height, "Hall of Finishers", (200, 0, 0), (0, 0, 0)]
win_buttons = [win_card,try_again, new_level, show_score]
lose_buttons = [lose_card,try_again, new_level]

score_width = 400
score_height = 50
score_gap = 10
scores = [(WINDOW_WIDTH - score_width)//2, 110, score_width, score_height, "----", (93, 23, 255), (255, 255, 255)]

import sys
import os
def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)
