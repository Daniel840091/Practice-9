import pygame
from player import MusicPlayer

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

font = pygame.font.Font(None, 36)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

playlist = [
    "music/guitar.mp3",
    "music/piano.mp3"
]

player = MusicPlayer(playlist)

running = True
while running:
    screen.fill(WHITE)

    text = font.render(f"Track: {playlist[player.current]}", True, BLACK)
    screen.blit(text, (50, 150))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                player.play()
            elif event.key == pygame.K_s:
                player.stop()
            elif event.key == pygame.K_n:
                player.next()
            elif event.key == pygame.K_b:
                player.previous()
            elif event.key == pygame.K_q:
                running = False

    pygame.display.flip()

pygame.quit()