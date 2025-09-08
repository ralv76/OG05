import pygame
import random

pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Игра Тир")
icon = pygame.image.load("fon.jpg")
pygame.display.set_icon(icon)

target_width = 80
target_height = 80
target_img = pygame.image.load("target.svg")
target_img = pygame.transform.scale(target_img, (target_width, target_height))
#target_img = pygame.image.load("target2.png")

target_x = random.randint(0, SCREEN_WIDTH - target_width)
target_y = random.randint(0, SCREEN_HEIGHT - target_height)

color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

mouse_x = 0
mouse_y = 0


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if target_x < mouse_x < target_x + target_width and target_y < mouse_y < target_y + target_height: 
               target_x = random.randint(0, SCREEN_WIDTH - target_width)
               target_y = random.randint(0, SCREEN_HEIGHT - target_height)
    
    screen.blit(icon, (0, 0))
    screen.fill(color)
    screen.blit(target_img, (target_x, target_y))  # Отрисовываем мишень

    font = pygame.font.Font(None, 36)
    text = font.render(f"x, y =: {mouse_x}, {mouse_y}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    #pygame.display.flip()
    pygame.display.update()

pygame.quit()