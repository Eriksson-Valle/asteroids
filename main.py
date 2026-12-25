import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()
    clock = pygame.time.Clock()     # Helps set tick rate
    dt = 0.0        # Temp 'blank' value for later tic rate, must be FLOAT. #Technically not needed
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")  # Checks pygame version
    print(f"Screen width: {SCREEN_WIDTH}")          # Prints resolution
    print(f"Screen height: {SCREEN_HEIGHT}")        # defined in constants.py
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))     # Starts the screen
    ship= Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)       # Centers player ship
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
        ship.update(dt)             # Updates ship data based on input
        pygame.Surface.fill(screen, "black")    # Sets background
        ship.draw(screen)           # Updates player ship on screen grid
        pygame.display.flip()       # Produces frame


if __name__ == "__main__":
    main()
