import random
import time
import settings

def init(level):
        
   board = [[Cell() for _ in range(settings.level_y[level-1])] for _ in range(settings.level_x[level-1])]
   return board

def make_board(row, column, level, first_x, first_y, board):

    random.seed(time.time())

    first = (first_x, first_y)
    max_radius = random.randint(2, settings.level_r[level-1])          # maximum distance from first click
    num_safe = random.randint(2, settings.level_r[level-1])  # number of safe squares

    safe = set()
    safe.add(first)  # first click always safe
    safe.add((first[0]-1, first[1]))
    safe.add((first[0]+1, first[1]))
    safe.add((first[0]-1, first[1]-1))
    safe.add((first[0]-1, first[1]+1))
    safe.add((first[0], first[1]-1))
    safe.add((first[0], first[1]+1))
    safe.add((first[0]+1, first[1]+1))
    safe.add((first[0]+1, first[1]-1))
    frontier = [first]  # cells to expand from

    while len(safe) < num_safe and frontier:
        # pick a random cell from the current frontier
        x, y = random.choice(frontier)

        neighbors = [
            (x-1, y), (x+1, y), (x, y-1), (x, y+1),
            (x-1, y-1), (x-1, y+1), (x+1, y-1), (x+1, y+1)
        ]


        random.shuffle(neighbors)
        
        for nx, ny in neighbors:
            # check bounds
            if 0 <= nx < row and 0 <= ny < column:
                # check radius
                if abs(nx - first[0]) <= max_radius and abs(ny - first[1]) <= max_radius:
                    if (nx, ny) not in safe:
                        safe.add((nx, ny))
                        frontier.append((nx, ny))
                        break  # add one neighbor at a time

        frontier.remove((x, y))  # remove the cell from frontier

    print("done making saf zone")

    bombs = set()
    while len(bombs) < settings.level_m[level-1]:
        new_bomb = (random.randint(0, row-1), random.randint(0, column-1))
        if new_bomb not in safe:
            bombs.add(new_bomb)
    
    for bomb in bombs:
        board[bomb[0]][bomb[1]].setVal("B")
    
    print("done making bomb")
    for i in range(row):
        for j in range(column): 

            if board[i][j].getVal() != "B":
                num_bomb = 0
                if j-1 >= 0 and i-1 >= 0: # up and left
                    if board[i-1][j-1].getVal() == "B":
                        num_bomb+=1
                if j-1 >= 0: # left
                    if board[i][j-1].getVal() == "B":
                        num_bomb+=1
                if j-1 >= 0 and i+1 < row: #  down and left
                    if board[i+1][j-1].getVal() == "B":
                        num_bomb+=1
                if i-1 >= 0: # up
                    if board[i-1][j].getVal() == "B":
                        num_bomb+=1
                if i+1 < row: # down
                    if board[i+1][j].getVal() == "B":
                        num_bomb+=1
                if j+1 < column and i-1 >= 0: # up and right
                    if board[i-1][j+1].getVal() == "B":
                        num_bomb+=1
                if j+1 < column: # right
                    if board[i][j+1].getVal() == "B":
                        num_bomb+=1 
                if j+1 < column and i+1 < row: # down and right
                    if board[i+1][j+1].getVal() == "B":
                        num_bomb+=1       
                
                if num_bomb == 0:
                    board[i][j].setVal(" ")
                else:
                    board[i][j].setVal(str(num_bomb))
                
                if (i, j) in safe:
                    board[i][j].touch(1)
                    

    print("complete baord")
    return board

class Cell:
    
    def __init__(self, val=" "):
        self.val = val
        self.flag = False
        self.bust = False
        self.click = False

    def flagged(self):
        return self.flag

    def splooged(self):
        return self.bust
    
    def clicked(self):
        return self.click

    def getVal(self):
        return self.val
    
    def setVal(self, value):
        self.val = value
    
    def touch(self, button):

        if button == 1:

            if  (self.flag):
                return      
              
            elif (self.val == "B"):
                self.bust = True

            elif self.val.isdigit():
                names = ["one","two","three","four","five","six","seven","eight"]
                if self.val.isdigit():
                        self.setVal(names[int(self.val)-1])
            self.click = True   

        else:
            if not self.click:
                self.flag = not self.flag
