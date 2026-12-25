import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot

class Player(CircleShape):      # Inherets from circleshape.py. Player has .rotation value
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0

# Not Written By Me--------------------------------------------------
#
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
#
# Not Written By Me--------------------------------------------------

    def draw(self, screen):     # Calls polygon from pygame and triangle from above to draw player ship
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):       # Changes angle of player ship when provided input
        self.rotation += (PLAYER_TURN_SPEED * dt)

# Not Written By Me--------------------------------------------------
#
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
#
#Not Written By Me--------------------------------------------------

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        self.shoot_timer -= dt
        if keys[pygame.K_SPACE]:
        #    self.shoot_timer -= dt
            self.shoot()


    def shoot(self):
        if(self.shoot_timer > 0):
            return
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        bullet = Shot(self.position, SHOT_RADIUS)
        bullet.velocity = (pygame.Vector2(0, 1).rotate(self.rotation)) * PLAYER_SHOOT_SPEED


#Not Written By Me--------------------------------------------------
#
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
#
# Not written by me
