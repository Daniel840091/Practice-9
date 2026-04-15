import pygame
from ball import Ball
pygame.init()
WIDTH = 800
HEIGHT = 600
WHITE = (255, 255, 255)
RED = (255, 0, 0)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Ball")

clock = pygame.time.Clock()

ball = Ball(
    x=WIDTH // 2,
    y=HEIGHT // 2,
    radius=25,
    color=RED,
    screen_width=WIDTH,
    screen_height=HEIGHT,
    step=20
)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                ball.move(-ball.step, 0)
            elif event.key == pygame.K_RIGHT:
                ball.move(ball.step, 0)
            elif event.key == pygame.K_UP:
                ball.move(0, -ball.step)
            elif event.key == pygame.K_DOWN:
                ball.move(0, ball.step)
    screen.fill(WHITE)
    ball.draw(screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()