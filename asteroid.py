from circleshape import CircleShape
import pygame
import constants
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

        self.radius = radius
        self.x = x
        self.y = y


    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_number = random.uniform(20, 50)
            new_asteroid_movement_vector = self.velocity.rotate(random_number)
            new_asteroid_movement_vector2 = self.velocity.rotate(random_number * (-1))
            new_asteroids_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position[0], self.position[1], new_asteroids_radius)
            asteroid1.velocity = new_asteroid_movement_vector * 1.2
            asteroid2 = Asteroid(self.position[0], self.position[1], new_asteroids_radius)
            asteroid2.velocity = new_asteroid_movement_vector2 * 1.2
