import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from explosion import Explosion

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    points = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    explosions = pygame.sprite.Group()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    Explosion.containers = (explosions, drawable)
    field1 = AsteroidField()
    player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print(f"Score: {points}")
                return
        screen.fill("black")
        updatable.update(dt)
        for explosion in explosions:
            if hasattr(explosion, "timer"):
                explosion.update(dt)
            else:
                explosion.set_timer()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    Explosion(
                        asteroid.position[0],
                        asteroid.position[1],
                        asteroid.radius
                    )
                    asteroid.split()
                    points += 1
            if asteroid.collides_with(player1):
               log_event("player_hit")
               print("Game over!")
               print(f"Score: {points}")
               points = 0
               player1.kill()
               for shot in shots:
                   shot.kill()
               for asteroid in asteroids:
                   asteroid.kill()
               player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
               #sys.exit()
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
