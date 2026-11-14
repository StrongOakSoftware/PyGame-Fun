
import pygame
from KeyboardInput import KeyboardInput
from Player import Player

class Main:
    CLOCK_TICK_RATE = 60
    GAME_SPEED = 5

    def __init__(self):
        self.keyboard_input = KeyboardInput()
        self.player = Player(100, 100)
        self.run_game()

    def run_game(self):
        pygame.init()
        screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("My Game")
        clock = pygame.time.Clock()

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            direction = self.keyboard_input.update(event)

            if direction:
                self.player.move(direction[0] * self.GAME_SPEED, direction[1] * self.GAME_SPEED)

              # Move player based on direction
            if direction:
                print(f"Direction: {direction}")
                pass

            # Rendering
            screen.fill((0, 0, 0))
            self.player.draw(screen)

            pygame.display.flip()
            clock.tick(self.CLOCK_TICK_RATE)

        pygame.quit()

 

if __name__ == "__main__":
    main = Main()