
import pygame
import KeyboardInput

class Main:

    def __init__(self):
        self.keyboard_input = KeyboardInput.KeyboardInput()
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
                print(f"Direction: {direction}")
                pass

            screen.fill((0, 0, 0))
            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

 

if __name__ == "__main__":
    main = Main()