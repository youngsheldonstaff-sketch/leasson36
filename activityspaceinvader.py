import math
import pygame
import random


screen_sx,screen_sy, ps_x, ps_y = 800,500,370,380
em_srx, em_sry = 50,150
emspeedx,emspeedy = 4,40

bulletspeed= 10
collision_dis = 70


pygame.init()

screen = pygame.display.set_mode((screen_sx,screen_sy))

bgimage = pygame.image.load("download.jpg")

pygame.display.set_caption("space invader")

ufo = pygame.image.load("ufo.avif")
pygame.display.set_icon("ufo.png")

playerimage = pygame.image.load("download(1).jpg")

playx,play = ps_x,ps_y

playerxchange = 0

enemyimage = []
enemyx = []
enemyy= []

en_xchange =[]
en_ychange = []

no_en = 6

for i in range(no_en):
    enemyimage.append(pygame.image.load("enemy.png"))
    enemyx.append(random.randint(0,screen_sx-64))
    enemyy.append(random.randint(em_sry.em_srx))
    en_xchange.append(emspeedx)
    en_ychange.append(enemyy)

#bullet

bulletimage = pygame.image.load("bullet.png")
bulletx= 0
bullety = play
bulletx_change = 0
bullety_change = bulletspeed

bulletstate = "ready"


#score
score_value = 0

font = pygame.font.Font("freesansbold",32)

textx,texty =  10,10

overfont = pygame.font.Font("freesansbold",64)

def showscore(x,y):
    score = font.render(f"score = {score_value}", True, (255,255,255))
    screen.blit(score,(x,y))


def game_o():
    over_text = overfont.render("GAME OVER", True, (255,255,255))
    screen.blit(over_text,(200,250))

def draw_player(x,y):
    screen.blit(playerimage,(x,y))

def draw_enemy(x,y,i):
    screen.blit(ufo[i],(x,y))

def fire_bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimage,(x+16,y+10))

def is_collision(enemyx,enemyy,bulletx,bullety):
    distance = math.sqrt((enemyx- bulletx)**2 + (enemyy- bullety)**2)
    return distance < collision_dis


running = True

while running:
    screen.fill(0,0,0)
    screen.blit(bgimage,(0,0))

    for event in pygame.event.get():
        if event == pygame.quit():
            running = False
        if event.type == pygame.KEYDOWN:
            if event.type == pygame.K_LEFT:
                playerxchange = -5
            if event.type == pygame.K_RIGHT:
                playerxchange = 5

            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletx = playx
                fire_bullet(bulletx,bullety)
        if event.type == pygame.KEY_UP and event.key in [pygame.K_LEFT,pygame.K_RIGHT]:
            playerxchange = 0

    playx += playerxchange
    playx = max(0,min(playx,screen_sx - 64))

    for i in range(no_en):
        if enemyy[i] > 340:
            for j in range(no_en):
                enemyy[j]  = 2000
            game_o()
            break
            
        enemyx[i] += en_xchange[i]
        if enemyx[i] <= 0 or enemyx[i] > screen_sy -64:
            en_xchange[i] *= -1
            enemyy[i] +=en_ychange[i]
        

        if is_collision(enemyx[i],enemyy[i],bulletx,bullety):
            bullety = ps_y
            bullet_state = "ready"
            score_value += 1
            enemyx[i] = random.randint(0,screen_sy - 64)
            enemyy[i] = random.randint(em_srx,em_sry)
        

        draw_enemy(enemyx[i],enemyy[i],i)
    
    if bullety <= 0:
        bullety = ps_y
        bullet_state = "ready"
    
    elif bullet_state == "fire":
        fire_bullet(bulletx,bullety)
        bullety -= bullety_change
    
    draw_player(playx,play)
    showscore(textx,texty)
    pygame.display.update()



    
