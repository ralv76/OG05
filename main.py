import pygame
import random

pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Игра Тир")
icon = pygame.image.load("fon.jpg")
pygame.display.set_icon(icon)

target_img = pygame.image.load("target.svg")
#target_img = pygame.image.load("target2.png")
target_width = 40
target_height = 40
target_x = random.randint(0, SCREEN_WIDTH - target_width)
target_y = random.randint(0, SCREEN_HEIGHT - target_height)

color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            #pygame.quit()
            #sys.exit()
    
    screen.blit(icon, (0, 0))
    screen.blit(target_img, (target_x, target_y))  # Отрисовываем мишень
    pygame.display.flip()


pygame.quit()