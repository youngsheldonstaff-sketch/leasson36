import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Custom Color Event")

white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 255)
green = (0, 255, 0)
yellow = (255, 255, 0)

sprite1 = pygame.Rect(100, 100, 50, 50)
sprite2 = pygame.Rect(300, 200, 50, 50)

color1 = red
color2 = blue

CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)  

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR_EVENT:
           
            if color1 == red:
                color1 = green
            else:
                color1 = red
            if color2 == blue:
                color2 = yellow
            else:
                color2 = blue

    screen.fill(white)
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()