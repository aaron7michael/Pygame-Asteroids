import pygame
from pygame.math import Vector2

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward: Vector2 = pygame.Vector2(0, 1).rotate(self.rotation)
        right: Vector2 = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a: Vector2 = self.position + forward * self.radius
        b: Vector2 = self.position - forward * self.radius - right
        c: Vector2 = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(surface = screen, color = "white", points = self.triangle(), width = LINE_WIDTH)

    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt = dt * -1)

        if keys[pygame.K_d]:
            self.rotate(dt = dt)

        if keys[pygame.K_w]:
            self.move(dt = dt)

        if keys[pygame.K_s]:
            self.move(dt = dt * -1)

    def move(self, dt):
        unit_vector: Vector2 = pygame.Vector2(0, 2)
        movement_vector: Vector2 = unit_vector.rotate(self.rotation)
        movement_vector *= PLAYER_SPEED * dt
        self.position += movement_vector
