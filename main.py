import time
import pygame

pygame.init()


screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
draw_interval = 1 / 60


def handle_input():
    running = True
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    return running


def update():
    pass


def draw():
    screen.fill((0, 0, 0))
    pygame.display.flip()


running = True
next_draw_time = time.perf_counter()

while running:
    running = handle_input()
    if not running:
        break

    update()

    current_time = time.perf_counter()
    if current_time >= next_draw_time:
        draw()
        next_draw_time = current_time + draw_interval

    clock.tick(60)

pygame.quit()
    