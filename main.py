import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    clock = pygame.time.Clock()     # Helps set tick rate
    dt = 0.0        # Temp 'blank' value for later tic rate, must be FLOAT. #Technically not needed
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")  # Checks pygame version
    print(f"Screen width: {SCREEN_WIDTH}")          # Prints resolution
    print(f"Screen height: {SCREEN_HEIGHT}")        # defined in constants.py
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))     # Starts the screen
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    ship= Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)       # Centers player ship

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    field =  AsteroidField()

    while True:         # Game suspended inside while loop
        log_state()
# Not Written By Me--------------------------------------------------
#
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
#
# Not Written By Me--------------------------------------------------

        dt = clock.tick(60)/1000    # Sets tick rate
        updatable.update(dt)
        for a in asteroids:
            if(ship.collides_with(a)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if(s.collides_with(a)):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()

        pygame.Surface.fill(screen, "black")    # Sets background
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()       # Produces frame


if __name__ == "__main__":
    main()
