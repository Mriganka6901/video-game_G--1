
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Car Movement")

clock = pygame.time.Clock()

cars = [
    [random.randint(50, 750), random.randint(0, 500)]
    for _ in range(3)
]
player = [75, 520]
player_speed = 7
speed = 6
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player[0] += player_speed
    if keys[pygame.K_UP]:
        player[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player[1] += player_speed

    player[0] = max(0, min(750, player[0]))
    player[1] = max(0, min(570, player[1]))

    screen.fill((30, 30, 30))

    player_rect = pygame.Rect(*player, 50, 30)
    pygame.draw.rect(screen, "blue", player_rect)

    for car in cars:
        car_rect = pygame.Rect(*car, 50, 30)
        pygame.draw.rect(screen, (0, 255, 0), car_rect)

        if player_rect.colliderect(car_rect):
            print("GAME OVER!")
            running = False

        car[1] += speed
        if car[1] > 600:
            car[1] = -30
            car[0] = random.randint(50, 750)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

