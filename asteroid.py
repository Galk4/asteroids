from circleshape import CircleShape
import pygame
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.Surface, color: str, position: pygame.Vector2, radius: float, line_width: int) -> None:
        pygame.draw.circle(screen, color, position, radius, line_width)
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)