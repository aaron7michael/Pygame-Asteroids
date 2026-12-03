import pygame
from pygame.math import Vector2

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIUS


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: int = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward: Vector2 = pygame.Vector2(0, 1).rotate(self.rotation)
        right: Vector2 = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a: Vector2 = self.position + forward * self.radius
        b: Vector2 = self.position - forward * self.radius - right
        c: Vector2 = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(surface=screen, color="white", points=self.triangle(), width=LINE_WIDTH)
