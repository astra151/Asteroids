import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event


class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        velocity1 = self.velocity.rotate(angle)
        velocity2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid1.velocity = velocity1 * 1.2
        asteroid2.velocity = velocity2 * 1.2

    def shape(self) -> list[pygame.Vector2]:
        angle = random.uniform(0, 20)
        edge = pygame.Vector2(0, 1) * ((self.radius * 0.8) + random.uniform(0, 1))
        a = self.position + edge.rotate(angle)
        b = self.position + edge.rotate(angle + 45)
        c = self.position + edge.rotate(angle + 90)
        d = self.position + edge.rotate(angle + 135)
        e = self.position + edge.rotate(angle + 180)
        f = self.position + edge.rotate(angle + 225)
        g = self.position + edge.rotate(angle + 270)
        h = self.position + edge.rotate(angle + 315)
        return [a, b, c, d, e, f, g, h]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "brown", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
