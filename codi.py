import pygame

# start pygame
pygame.init()

# create screen
screen = pygame.display.set_mode((600, 400))

running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # background color
    screen.fill((200, 200, 200))

    # draw rectangle element
    pygame.draw.rect(screen, (255, 0, 0), (250, 150, 100, 50))

    pygame.display.update()

pygame.quit()