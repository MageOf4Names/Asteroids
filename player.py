import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot

# Create the class for the player object
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0.0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # Draws the object on the screen
    def draw(self, screen):
        return pygame.draw.polygon(screen, pygame.Color(255, 255, 255), self.triangle(), LINE_WIDTH)

    # Updates the player's position and rotation
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.cooldown -= dt

        if keys[pygame.K_a]:
            # make the player turn left when 'a' is pressed
            self.rotate(-1 * dt)
        if keys[pygame.K_d]:
            # make the player turn right when 'd' is pressed
            self.rotate(dt)
        if keys[pygame.K_w]:
            # make the player move forward when 'w' is pressed
            self.move(dt)
        if keys[pygame.K_s]:
            # make the player move backward when 's' is pressed
            self.move(-1 * dt)
        if keys[pygame.K_SPACE]:
            # call the shoot method
            self.shoot()

    # Turns the player according to input
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    # Moves player according to elapsed time
    def move(self, dt):
        # Create a unit vector and rotate it according to the player's current angle
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        # Find distance moved according to elapsed time and apply it to player's position
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
    
    # Creates a new shot and initializes it
    def shoot(self):
        # If the cooldown is not active, create a new shot with rotation matching the player
        if self.cooldown <= 0:
            bullet = Shot(self.position[0], self.position[1])
            bullet.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
            self.cooldown = PLAYER_SHOOT_COOLDOWN