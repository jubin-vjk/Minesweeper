import pygame

import settings
import board

screen = None
gameOn = False
field = None
level = None
time = None
time_f = "0:00"
pause = False
fallingEdge = False
stoppage = None


def init_game():
    
    global screen, clock
    pygame.init()
    clock = pygame.time.Clock()
    icon = pygame.image.load(settings.resource_path("assets/bomb.png"))
    pygame.display.set_icon(icon)
    screen = pygame.display.set_mode((settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT))
    pygame.display.set_caption(settings.WINDOW_NAME)
    screen.fill((0, 0, 0))

    start()
    
def start():
    
    global level
    running = True

    screen.fill((0, 0, 0))
    for button in settings.buttons:

        x = button[0]
        y = button[1]
        w = button[2]            
        h = button[3]
        text = button[4]
        color = button[5]
        text_color = button[6]

        rect = pygame.Rect(x, y, w, h)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 50) 

        pygame.draw.rect(screen, color, rect)  
        text_surf = font.render(text, True, text_color)  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect) 
        
    pygame.display.flip()

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0]
                y = event.pos[1]
                y_min = [290, 430, 570]
                y_max = [390, 530, 670]
                if x >= 200 and x <= 600:
                    for i in range(3):
                        if y >= y_min[i] and y <= y_max[i]:
                            running = False
                            level = i+1
                            run() 

def run():

    global gameOn, field, time, time_f, pause, fallingEdge
    
    field = board.init(level)
    
    screen.fill((0, 0, 0))
    update_screen()
 
    safe_sq = (settings.level_x[level-1] * settings.level_y[level-1]) - settings.level_m[level-1]
    found_sq = 0

    first_click = True
    time = None
    gameOn = True
    while gameOn:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                gameOn = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.pos[1] >= 15 and event.pos[1] <= 95:
                    if event.pos[0] >= 277.5 and event.pos[0] <= 517.5:
                        time = None
                        run()
                    if event.pos[0] >= 540 and event.pos[0] <= 780:
                        if pause:
                            fallingEdge = True
                        pause = not pause
                elif not pause:
                    x, y = get_coordinates(event.pos[0], event.pos[1])
                    if x != -1 and y != -1:

                        if first_click:
                            field = board.make_board(settings.level_x[level-1], settings.level_y[level-1], level, x, y, field)
                            implosion(x, y)
                            first_click = False

                        found_sq = check_cell(x, y, int(event.button))

        if not first_click:
            seconds = timekeeper() // 1000
            minutes = seconds // 60
            seconds %= 60
            if not pause:
                time_f = f"{minutes}:{seconds:02}"
            update_screen()

            if found_sq == -1:
                gameOn = False
                lose()
            if found_sq == safe_sq:
                i = 0   
                walking = True     
                while walking:
                    i+=1
                    for event in pygame.event.get():

                        if event.type == pygame.QUIT:
                            gameOn = False
                            walking = False
                            pygame.quit()

                        if event.type == pygame.MOUSEBUTTONDOWN:
                            walking = False

                    if i >= 2000:
                        walking = False
                gameOn = False
                win() 
             
def get_coordinates(mouse_x, mouse_y):

    cell_w = settings.cell_w[level - 1]
    cell_h = settings.cell_h[level - 1]
    gap = settings.cell_gap

    if mouse_y <= 110:
        return -1, -1
    
    mouse_y -= settings.board_y
    mouse_x -= settings.board_x

    step_x = cell_w + gap 
    step_y = cell_h + gap

    col = mouse_x // step_x
    row = mouse_y // step_y 

    if mouse_x % step_x > cell_w or mouse_y % step_y > cell_h:
        return -1, -1

    if row < 0 or col < 0:
        return -1, -1
    if row >= len(field) or col >= len(field[0]):
        return -1, -1

    return int(row), int(col)

def check_cell(x, y, button):

    global pause

    found = 0
    if not pause:
        field[x][y].touch(button)
        
        if field[x][y].splooged():
            explosion()
            return -1
        
        elif field[x][y].getVal() == " ":
            implosion(x, y)
        
        
        for row in field:
            for cell in row:
                if cell.clicked() and not cell.flagged():
                    found+=1

    return found

def update_screen():

    screen.fill((0, 0, 0))
    for button in settings.components:
        x = button[0]
        y = button[1]
        w = button[2]            
        h = button[3]
        text = time_f if button[4] == "timer" else button[4]
        color = button[5]
        text_color = button[6]

        rect = pygame.Rect(x, y, w, h)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 50) 

        pygame.draw.rect(screen, color, rect)  
        text_surf = font.render(text, True, text_color)  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect)

    if pause:
        rect = pygame.Rect(10, 110, 780, 630)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 70) 

        pygame.draw.rect(screen, (255, 255, 255), rect)  
        text_surf = font.render(("PAUSED"), True, (0, 0, 0))  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect) 

    else:
        rows = 0
        for row in field:

            columns = 0
            for cell in row:

                w = settings.cell_w[level-1]            
                h = settings.cell_h[level-1]
                x = (settings.cell_gap + w) * columns + settings.board_x
                y = (settings.cell_gap + h) * rows + settings.board_y

                if not cell.clicked() and not cell.splooged(): # hidden squares
                    color = (128, 128, 128)
                    rect = pygame.Rect(x, y, w, h)
                    pygame.draw.rect(screen, color, rect)

                if cell.splooged() and cell.getVal() == "B": # exlpoded mines
                    image_surface = pygame.image.load(settings.resource_path("assets/bomb.png")).convert_alpha()
                    image_surface = pygame.transform.scale(image_surface, (w, h))
                    image_rect = image_surface.get_rect(topleft=(x, y))
                    screen.blit(image_surface, image_rect)
                
                elif cell.clicked():
                    if cell.getVal() == " " or cell.getVal() == "R": # empty squares
                        color = (90, 90, 90)
                        rect = pygame.Rect(x, y, w, h)                          
                        pygame.draw.rect(screen, color, rect)
                    else: # revealed numbers
                        path = "assets/" + cell.getVal() + ".png"
                        image_surface = pygame.image.load(settings.resource_path(path)).convert_alpha()
                        image_surface = pygame.transform.scale(image_surface, (w, h))
                        image_rect = image_surface.get_rect(topleft=(x, y))
                        screen.blit(image_surface, image_rect)

                if cell.flagged(): # flagged cells
                    path = "flag.png" if gameOn else "bomb.png" 
                    image_surface = pygame.image.load(settings.resource_path(f"assets/{path}")).convert_alpha()
                    image_surface = pygame.transform.scale(image_surface, (w, h))
                    image_rect = image_surface.get_rect(topleft=(x, y))
                    screen.blit(image_surface, image_rect)
                columns+=1
            rows+=1 
            
    pygame.display.flip()

def explosion():

    global field, gameOn
    gameOn = False
    for row in field:
        for cell in row:
            if cell.getVal() == "B":
                cell.touch(1)
                update_screen()
    running = True   

    i = 0        
    while running:
        i+=1
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                gameOn = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                running = False

        if i >= 2000:
            running = False

    return 0

def implosion(x, y):
    global field

    if field[x][y].flagged() and field[x][y].clicked():
        return 0

    field[x][y].touch(1)
    field[x][y].setVal("R")

    dx = [-1, -1, -1, 0, 0, 1, 1, 1]
    dy = [-1, 0, 1, -1, 1, -1, 0, 1]

    for i in range(8):
        if (x+dx[i] < settings.level_x[level-1] and x+dx[i] >= 0) and (y+dy[i] < settings.level_y[level-1] and y+dy[i] >= 0):

            if field[x+dx[i]][y+dy[i]].getVal() == " ":
                implosion(x+dx[i], y+dy[i])

            elif field[x+dx[i]][y+dy[i]].getVal().isdigit():
                check_cell(x+dx[i], y+dy[i], 1)
                field[x+dx[i]][y+dy[i]].touch(1)

def win():

    screen.fill((0, 0, 0))
    for button in settings.win_buttons:
        x = button[0]
        y = button[1]
        w = button[2]            
        h = button[3]
        text = time_f if button[4] == "timer" else button[4]
        color = button[5]
        text_color = button[6]

        rect = pygame.Rect(x, y, w, h)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 30) 

        pygame.draw.rect(screen, color, rect)  
        text_surf = font.render(text, True, text_color)  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect) 
    
    pygame.display.flip()

    running = True
    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0]
                y = event.pos[1]
                y_min = [290, 430, 570]
                y_max = [390, 530, 670]
                if x >= 200 and x <= 600:
                    for i in range(3):
                        if y >= y_min[i] and y <= y_max[i]:
                            running = False
                            if i == 0:
                                run()
                            if i == 1:
                                start()
                            if i == 2:
                                scores()

def lose():

    screen.fill((0, 0, 0))
    for button in settings.lose_buttons:
        x = button[0]
        y = button[1]
        w = button[2]            
        h = button[3]
        text = button[4]
        color = button[5]
        text_color = button[6]

        rect = pygame.Rect(x, y, w, h)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 30) 

        pygame.draw.rect(screen, color, rect)  
        text_surf = font.render(text, True, text_color)  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect) 
    
    pygame.display.flip()

    running = True
    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0]
                y = event.pos[1]
                y_min = [290, 430, 570]
                y_max = [390, 530, 670]
                if x >= 200 and x <= 600:
                    for i in range(2):
                        if y >= y_min[i] and y <= y_max[i]:
                            if i == 0:
                                run()
                            if i == 1:
                                start()

def timekeeper():
    global time, fallingEdge, stoppage
    
    if not gameOn:
        return time

    if time is None:
        time = pygame.time.get_ticks() 
    
    if pause:
        stoppage = pygame.time.get_ticks() - time
        return time       

    now = pygame.time.get_ticks()
    elapsed_ms = now - time  

    if fallingEdge:
        fallingEdge = False
        elapsed_ms = now - time - stoppage
    return elapsed_ms

def scores():
    
    match level:
        case 1:
            path = "score_table/easy.txt"
        case 2:
            path = "score_table/medium.txt"
        case 3:
            path = "score_table/hard.txt"

    minutes, seconds = map(int, time_f.split(":"))
    time = minutes * 60 + seconds

    scores = [-1]*10
    names = [" "] * 10
    with open(settings.resource_path(path), 'r') as f:
        i = 0
        for line in f:
            name, score = line.split(":")
            score = int(score.strip())
            name = name.strip()
            scores[i] = score
            names[i] = name
            i+=1
    
    place = -1
    if time < scores[9]:
        scores[9] = time
        place = 9
    
    else: 
       
        for i in range(len(scores)):
            
            if scores[i] == -1:
                scores[i] = time
                place = i
       

    font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 50)

    player = ""
    if place != -1:

        running = True
        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and player:
                        running = False
                    elif event.key == pygame.K_BACKSPACE:
                        player = player[:-1]
                    elif len(player) < 12 and event.unicode.isprintable():
                        player += event.unicode

            screen.fill((30, 30, 30))
            text_surface = font.render("Enter Name: " + player, True, (255, 255, 255))
            screen.blit(text_surface, (20, 80))

            pygame.display.flip()

    names.insert(place, player)
    
    with open(settings.resource_path(path), "w") as f:
        for i in range(len(scores)):
            f.write(f"{names[i]}: {int(scores[i])}\n")
    
    screen.fill((73, 23, 255))

    for button in settings.components:

        x = button[0]
        y = button[1]
        w = button[2]            
        h = button[3]
        if button[4] == "timer":
            text = time_f
        elif button[4] == "PAUSE":
            text = "MENU"
        else:
            text = button[4]
        
        color = button[5]
        text_color = button[6]

        rect = pygame.Rect(x, y, w, h)                          
        font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 50) 

        pygame.draw.rect(screen, color, rect)  
        text_surf = font.render(text, True, text_color)  
        text_rect = text_surf.get_rect(center=rect.center)         
        screen.blit(text_surf, text_rect) 
        
    for i in range(len(scores)):
        if scores[i] == -1:
            break
        else:
            
            w = settings.scores[2]            
            h = settings.scores[3]
            x = settings.scores[0] 
            y = settings.scores[1] + i*(settings.score_gap + h)
            
            minutes = scores[i] // 60
            seconds = scores[i] % 60
            mmss = f"{minutes}:{seconds:02}"
            text = f"{i+1}. {names[i]}: {mmss}"
            
            color = button[5]
            text_color = button[6]

            rect = pygame.Rect(x, y, w, h)                          
            font = pygame.font.Font(settings.resource_path("assets/font.ttf"), 50) 

            pygame.draw.rect(screen, color, rect)  
            text_surf = font.render(text, True, text_color)  
            text_rect = text_surf.get_rect(center=rect.center)         
            screen.blit(text_surf, text_rect)   
    
    pygame.display.flip()

    running = True
    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.pos[1] >= 15 and event.pos[1] <= 95:
                    if event.pos[0] >= 277.5 and event.pos[0] <= 517.5:
                        time = None
                        run()
                    if event.pos[0] >= 540 and event.pos[0] <= 780:
                        start()