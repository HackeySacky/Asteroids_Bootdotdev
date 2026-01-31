import pygame as pg
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pg.init()
    
    game_clock = pg.time.Clock()
    dt = 0
    
    print(f"Starting Asteroids with pygame version: {pg.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SCALED)
    pg.display.set_caption("Asteroids")

    while True:
        log_state()
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        screen.fill("black")
        dt = game_clock.tick(60)/1000
        pg.display.flip()



if __name__ == "__main__":
    main()
