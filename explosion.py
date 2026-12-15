import pygame
import random
from circleshape import CircleShape
from constants import *

class Explosion(CircleShape):

    def __init_(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def kiki(self, scaler: int) -> list[pygame.Vector2]:
        length = pygame.Vector2(0, 1) * self.radius * scaler * random.uniform(0.8, 1)
        a = self.position + length
        b = self.position + length.rotate(45)/2
        c = self.position + length.rotate(90)
        d = self.position - length.rotate(-45)/2
        e = self.position - length
        f = self.position - length.rotate(45)/2
        g = self.position - length.rotate(90)
        h = self.position + length.rotate(-45)/2
        return[a, b, c, d, e, f, g, h]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "yellow", self.kiki(1.5), LINE_WIDTH)
        pygame.draw.polygon(screen, "orange", self.kiki(1), LINE_WIDTH)
        pygame.draw.polygon(screen, "red", self.kiki(0.5), LINE_WIDTH)

    def set_timer(self) -> None:
        self.timer = 0

    def update(self, dt: float) -> None:
        self.timer += dt
        if self.timer > EXPLOSION_TIME:
            self.kill()
