import pygame
import random
from circleshape import CircleShape
from constants import *

class Explosion(CircleShape):

    def __init_(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def kiki(self) -> list[pygame.Vector2]:
        #forward = pygame.Vector2(0, 1)
        #right = pygame.Vector2(0, 1).rotate(90) * self.radius / 1.5
        #a = self.position + forward * self.radius
        #b = self.position - forward * self.radius - right
        #c = self.position - forward * self.radius + right
        #return [a, b, c]
        long = pygame.Vector2(0, 1) * self.radius * 1.5
        short =pygame.Vector2(0, 1).rotate(45) * self.radius / 2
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
        pygame.draw.polygon(screen, "yellow", self.kiki(), LINE_WIDTH)
