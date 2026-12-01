
import pygame
import random
import sys
import os

pygame.init()
pygame.mixer.init()

WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial",40)
font_big = pygame.font.SysFont("Arial",55)

PATH = r"C:\Users\ameen\flappy\\"

# ---------- LOAD IMAGES ----------
bg_day = pygame.image.load(r"C:\Users\ameen\flappy\background-day.png.png").convert()
bg_night = pygame.image.load(r"C:\Users\ameen\flappy\background-night.png.png").convert()

bird1 = pygame.image.load(r"C:\Users\ameen\flappy\bird1.png.png").convert_alpha()
bird2 = pygame.image.load(r"C:\Users\ameen\flappy\bird2.png.png").convert_alpha()

hit1 = pygame.image.load(r"C:\Users\ameen\flappy\hit1.png.png").convert_alpha()
hit2 = pygame.image.load(r"C:\Users\ameen\flappy\hit2.png.png").convert_alpha()

pipe_img = pygame.image.load(r"C:\Users\ameen\flappy\pipe-green.png.png").convert_alpha()

# ---------- SCALE ----------
bg_day = pygame.transform.scale(bg_day,(WIDTH,HEIGHT))
bg_night = pygame.transform.scale(bg_night,(WIDTH,HEIGHT))

bird1 = pygame.transform.scale(bird1,(34,24))
bird2 = pygame.transform.scale(bird2,(34,24))
hit1 = pygame.transform.scale(hit1,(34,24))
hit2 = pygame.transform.scale(hit2,(34,24))

pipe_img = pygame.transform.scale(pipe_img,(70,400))

# ---------- SOUNDS ----------
wing_sound = pygame.mixer.Sound(r"C:\Users\ameen\flappy\wing.wav")
hit_sound = pygame.mixer.Sound(r"C:\Users\ameen\flappy\hit.wav")
point_sound = pygame.mixer.Sound(r"C:\Users\ameen\flappy\point.wav")

# ---------- BIRD ----------
bird_x = 80
bird_y = 300
velocity = 0
gravity = 0.5
jump = -6
bird_frame = 0

# ---------- SCORE ----------
score = 0
high_score = 0

# ---------- GAME STATE ----------
game_over = False
paused = False
hit_frame = 0

# ---------- CREATE PIPE ----------
def create_pipe(x):

    if score < 20:
        gap = 150
    else:
        gap = 110

    pipe_center = random.randint(200,450)

    bottom = pipe_img.get_rect(midtop=(x,pipe_center))
    top = pipe_img.get_rect(midbottom=(x,pipe_center-gap))

    return {"top":top,"bottom":bottom,"scored":False}

# ---------- PIPES ----------
pipes = []
pipe_speed = 3

# create first pipes
pipes.append(create_pipe(WIDTH+200))
pipes.append(create_pipe(WIDTH+500))

# ---------- PIPE TIMER ----------
pipe_timer = pygame.USEREVENT
pygame.time.set_timer(pipe_timer,1500)

# ---------- BACKGROUND ----------
bg_x = 0

# ---------- LOAD HIGHSCORE ----------
if os.path.exists("highscore.txt"):
    with open("highscore.txt","r") as f:
        high_score = int(f.read())

def save_score():
    with open("highscore.txt","w") as f:
        f.write(str(high_score))

# ---------- MOVE PIPES ----------
def move_pipes():
    for pipe in pipes:
        pipe["top"].centerx -= pipe_speed
        pipe["bottom"].centerx -= pipe_speed

# ---------- DRAW PIPES ----------
def draw_pipes():
    for pipe in pipes:
        flipped = pygame.transform.flip(pipe_img,False,True)
        screen.blit(flipped,pipe["top"])
        screen.blit(pipe_img,pipe["bottom"])

# ---------- BACKGROUND ----------
def draw_background():

    global bg_x

    bg = bg_day if score < 10 else bg_night

    screen.blit(bg,(bg_x,0))
    screen.blit(bg,(bg_x+WIDTH,0))

    if not game_over:
        bg_x -= 1

    if bg_x <= -WIDTH:
        bg_x = 0

# ---------- BIRD ANIMATION ----------
def bird_animation():

    global bird_frame
    bird_frame += 1

    if bird_frame % 20 < 10:
        return bird1
    else:
        return bird2

# ---------- COLLISION ----------
def collision():

    bird_rect = bird1.get_rect(center=(bird_x,bird_y))

    for pipe in pipes:
        if bird_rect.colliderect(pipe["top"]) or bird_rect.colliderect(pipe["bottom"]):
            return True

    if bird_y >= HEIGHT or bird_y <= 0:
        return True

    return False

# ---------- SCORE ----------
def show_score():
    text = font.render(str(score),True,(255,255,255))
    screen.blit(text,(WIDTH//2-10,40))

# ---------- COUNTDOWN ----------
def countdown():

    count_font = pygame.font.SysFont("Arial",100,True)

    for num in ["3","2","1"]:

        draw_background()

        text = count_font.render(num,True,(255,255,255))
        rect = text.get_rect(center=(WIDTH//2,HEIGHT//2))

        screen.blit(text,rect)
        pygame.display.update()

        pygame.time.delay(800)

# ---------- PAUSE MENU ----------
def pause_menu():

    resume_button = pygame.Rect(120,280,160,50)
    exit_button = pygame.Rect(120,350,160,50)

    while True:

        overlay = pygame.Surface((WIDTH,HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0,0,0))
        screen.blit(overlay,(0,0))

        title = font_big.render("PAUSED",True,(255,255,255))
        screen.blit(title,(120,200))

        mouse = pygame.mouse.get_pos()

        pygame.draw.rect(screen,(0,150,0),resume_button)
        pygame.draw.rect(screen,(150,0,0),exit_button)

        screen.blit(font.render("RESUME",True,(255,255,255)),(150,295))
        screen.blit(font.render("EXIT",True,(255,255,255)),(170,365))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if resume_button.collidepoint(mouse):
                    return

                if exit_button.collidepoint(mouse):
                    pygame.quit()
                    sys.exit()

# ---------- START MENU ----------
def start_menu():

    title_font = pygame.font.SysFont("Arial",60,True)
    button_font = pygame.font.SysFont("Arial",30)

    start_button = pygame.Rect(130,320,140,50)
    exit_button = pygame.Rect(130,390,140,50)

    while True:

        draw_background()

        mouse = pygame.mouse.get_pos()

        title = title_font.render("FLAPPY BIRD",True,(255,255,0))
        screen.blit(title,(60,180))

        pygame.draw.rect(screen,(0,150,0),start_button)
        pygame.draw.rect(screen,(150,0,0),exit_button)

        screen.blit(button_font.render("START",True,(255,255,255)),(160,333))
        screen.blit(button_font.render("EXIT",True,(255,255,255)),(170,403))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if start_button.collidepoint(mouse):
                    return

                if exit_button.collidepoint(mouse):
                    pygame.quit()
                    sys.exit()

# ---------- START ----------
start_menu()
countdown()

# ---------- GAME LOOP ----------
while True:

    clock.tick(60)

    draw_background()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pipe_timer and not game_over:
            last_x = pipes[-1]["bottom"].centerx
            pipes.append(create_pipe(last_x+300))

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                velocity = jump
                wing_sound.play()

            if event.key == pygame.K_r and game_over:

                pipes.clear()
                pipes.append(create_pipe(WIDTH+200))
                pipes.append(create_pipe(WIDTH+500))

                score = 0
                bird_y = 300
                velocity = 0
                game_over = False

                countdown()

            if event.key == pygame.K_ESCAPE and not game_over:
                pause_menu()

    if not game_over:
        velocity += gravity
        bird_y += velocity
        move_pipes()

    pipes[:] = [p for p in pipes if p["top"].right > 0]

    draw_pipes()

    bird_surface = hit1 if game_over else bird_animation()

    rotation = velocity * -3
    bird_surface = pygame.transform.rotate(bird_surface,rotation)

    rect = bird_surface.get_rect(center=(bird_x,bird_y))
    screen.blit(bird_surface,rect)

    if not game_over:
        for pipe in pipes:
            if pipe["bottom"].centerx < bird_x and not pipe["scored"]:
                score += 1
                pipe["scored"] = True
                point_sound.play()

    show_score()

    if collision() and not game_over:
        hit_sound.play()
        game_over = True

        if score > high_score:
            high_score = score
            save_score()

    if game_over:

        over = font_big.render("GAME OVER",True,(255,0,0))
        restart = pygame.font.SysFont("Arial",28).render("Press R to Restart",True,(255,255,255))
        hs = pygame.font.SysFont("Arial",26).render("High Score: "+str(high_score),True,(255,255,255))

        screen.blit(over,(70,240))
        screen.blit(restart,(95,310))
        screen.blit(hs,(120,350))

    pygame.display.update()
