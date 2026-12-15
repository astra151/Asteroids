import pygame
import random
from circleshape import CircleShape
from constants import *

class Explosion(CircleShape):

    def __init_(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def kiki(self, scaler: int) -> list[pygame.Vector2]:
        long = pygame.Vector2(0, 1) * self.radius * scaler * random.uniform(0.8, 1)
        short =pygame.Vector2(0, 1).rotate(45) * self.radius * scaler * random.uniform(0.8, 1) / 2
        a = self.position + long
        b = self.position + short
        c = self.position + long.rotate(90)
        d = self.position + short.rotate(90)
        e = self.position + -long
        f = self.position - short
        g = self.position - long.rotate(90)
        h = self.position + -short.rotate(90)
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
