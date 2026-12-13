
import pygame
from KeyboardInput import KeyboardInput
from Player import Player

class Main:
    CLOCK_TICK_RATE = 60
    GAME_SPEED = 5
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600

    def __init__(self):
        self.keyboard_input = KeyboardInput()
        self.player = Player(100, 100)
        self.run_game()

    def run_game(self):
        pygame.init()
        screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        pygame.display.set_caption("My Game")
        clock = pygame.time.Clock()

        running = True
        direction = (0, 0)
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

   
            keyboard_input = self.keyboard_input.update(event)

            if keyboard_input is not None:
                direction = keyboard_input

            
            # if direction[0] > self.WINDOW_WIDTH - self.player.width:
            #     direction = (0, direction[1])
            # elif direction[0] < 0:
            #     direction = (self.WINDOW_WIDTH - self.player.width, direction[1])

            # if direction[1] > self.WINDOW_HEIGHT - self.player.height:
            #     direction = (direction[0], 0)
            # elif direction[1] < 0:
            #     direction = (direction[0], self.WINDOW_HEIGHT - self.player.height)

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