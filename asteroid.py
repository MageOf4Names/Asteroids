import pygame
import random
from logger import log_event
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    # Draw the asteroid hitbox
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    # Update the position of the asteroid
    def update(self, dt):
        self.position += self.velocity * dt

    # Splits larger asteroids when hit by a shot
    def split(self):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            dAngle = random.uniform(20, 50)
            # Create new velocity vectors and increase their speeds
            split1 = self.position.rotate(dAngle) * ASTEROID_SPLIT_SPEEDUP
            split2 = self.position.rotate(-1 * dAngle) * ASTEROID_SPLIT_SPEEDUP
            # Calculate new radius
            splitRad = self.radius = ASTEROID_MIN_RADIUS
            # Create the split asteroids
            right = Asteroid(self.position[0], self.position[1], splitRad)
            left = Asteroid(self.position[0], self.position[1], splitRad)
            # Reset velocity
            right.velocity = split1
            left.velocity = split2