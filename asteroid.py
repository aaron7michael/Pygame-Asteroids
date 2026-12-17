import random

import pygame
from pygame.math import Vector2

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        movement_vector: Vector2 = self.velocity * dt
        self.position += movement_vector

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        ast_angle: float = random.uniform(20, 50)
        velocity_vectors: list = [self.velocity.rotate(ast_angle), self.velocity.rotate(-ast_angle)]
        new_radius: float = self.radius - ASTEROID_MIN_RADIUS

        for vector in velocity_vectors:
            asteroid: Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid.velocity = vector * 1.2
