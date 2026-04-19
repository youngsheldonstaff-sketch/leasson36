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

bgimage = pygame.image.load("background.png")

pygame.display.set_caption("space invader")

ufo = pygame.image.load("ufo.png")
pygame.display.set_icon("ufo.png")

playerimage = pygame.image.load("player.png")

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


    
