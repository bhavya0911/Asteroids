import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTERIOD_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTERIOD_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand = random.uniform(20, 50)
        new_velocity = self.velocity.rotate(rand)
        next_velocity = self.velocity.rotate(-rand)
        new_radius = self.radius - ASTERIOD_MIN_RADIUS
        first = Asteroid(self.position.x, self.position.y, new_radius)
        first.velocity = new_velocity * 1.2
        second = Asteroid(self.position.x, self.position.y, new_radius)
        second.velocity = next_velocity

