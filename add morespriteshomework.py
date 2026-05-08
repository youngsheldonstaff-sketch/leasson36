
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Player vs Enemies")

white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 255)

player = pygame.Rect(300, 220, 30, 30)
enemies = []
for i in range(7):
    x = random.randint(0, 610)
    y = random.randint(0, 450)
    enemies.append(pygame.Rect(x, y, 30, 30))

score = 0
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player.y > 0:
        player.y -= 5
    if keys[pygame.K_DOWN] and player.y < 450:
        player.y += 5
    if keys[pygame.K_LEFT] and player.x > 0:
        player.x -= 5
    if keys[pygame.K_RIGHT] and player.x < 610:
        player.x += 5

    for enemy in enemies:
        if player.colliderect(enemy):
            score += 1
            enemy.x = random.randint(0, 610)
            enemy.y = random.randint(0, 450)

    screen.fill(white)
    pygame.draw.rect(screen, blue, player)
    for enemy in enemies:
        pygame.draw.rect(screen, red, enemy)

    text = font.render("Score: " + str(score), True, (0,0,0))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
