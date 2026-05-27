import pygame
import sys
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    # Base function objects
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    # Create object group
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # Add appropriate groups to the game objects
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Create the player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Create the asteroid field
    field = AsteroidField()

    # game loop
    while True:
        # Log the current state of the game
        log_state()

        # Wipe the previous screen
        screen.fill("black")

        # Check for events
        for event in pygame.event.get():
            # look for quit signal and exit game loop
            if event.type == pygame.QUIT:
                return

        # Process player actions and asteroid movements
        updatable.update(dt)
        for d in drawable:
            d.draw(screen)

        # Check collisions with the player for every asteroid
        for a in asteroids:
            if player.collide_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # Check collisions with asteroids for every shot
            for s in shots:
                if s.collide_with(a):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()

        # end of loop
        # Tick length is 60 seconds. Store that value / 1000 to get delta time in seconds
        dt = clock.tick(60) / 1000
        pygame.display.flip()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
