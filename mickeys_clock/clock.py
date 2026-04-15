import pygame
import datetime
import math


class MickeyClock:
    def __init__(self, center):
        self.center = center

    def draw_hand(self, screen, length, angle, color):
        rad = math.radians(angle - 90)

        x = self.center[0] + length * math.cos(rad)
        y = self.center[1] + length * math.sin(rad)

        pygame.draw.line(screen, color, self.center, (x, y), 5)

    def draw(self, screen):
        now = datetime.datetime.now()

        seconds = now.second
        minutes = now.minute

        sec_angle = seconds * 6
        min_angle = minutes * 6

        # секунды — красная
        self.draw_hand(screen, 200, sec_angle, (255, 0, 0))

        # минуты — чёрная
        self.draw_hand(screen, 150, min_angle, (0, 0, 0))