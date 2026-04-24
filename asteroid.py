import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
from random import uniform

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rot = uniform(20.0, 50.0)
        new_vec1 = self.velocity.rotate(rot)
        new_vec2 = self.velocity.rotate(-rot)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        new1 = Asteroid(self.position.x, self.position.y, new_rad)
        new2 = Asteroid(self.position.x, self.position.y, new_rad)

        new1.velocity = new_vec1 * 1.2
        new2.velocity = new_vec2 * 1.2