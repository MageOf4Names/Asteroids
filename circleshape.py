import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # Call Sprite's init according to existing containers
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        # Set position and radius according to input and initialize velocity to 0
        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    # Checks if two circle object are currently colliding
    def collide_with(self, other):
        # Finds distance between center points of itself and input
        dist = self.position.distance_to(other.position)
        # If distance is less than or equal to combined radius, circles overlap.
        if dist <= self.radius + other.radius:
            return True
        return False