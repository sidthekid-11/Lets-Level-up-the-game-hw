import pygame
import sys
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Custom Event Example")

white = (255, 255, 255)

color1 = (255, 0, 0)
color2 = (0, 0, 255)

change_color = pygame.USEREVENT + 1
pygame.time.set_timer(change_color, 1000)

running = True

while running:
    screen.fill(white)

    pygame.draw.rect(screen, color1, (150, 200, 120, 120))
    pygame.draw.rect(screen, color2, (500, 200, 120, 120))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == change_color:
            color1 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

            color2 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

    pygame.display.update()

pygame.quit()
sys.exit()#is this fine? i added two sprites that keep on changing colors
