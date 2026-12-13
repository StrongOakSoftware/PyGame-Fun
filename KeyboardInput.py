

import pygame


class KeyboardInput:
    def __init__(self):
        pass

    def update(self, event):
        movement_keys = {
            pygame.K_UP, 
            pygame.K_DOWN, 
            pygame.K_LEFT, 
            pygame.K_RIGHT,
            pygame.K_SPACE
        }

        if event.type == pygame.KEYDOWN:
            if event.key in movement_keys:
                key_pressed = event.key
                return self.get_direction(key_pressed)

    def get_direction(self, key_pressed):
        direction = [0, 0]  # [x, y]

        if key_pressed == pygame.K_UP:
            direction[1] -= 1
        if key_pressed == pygame.K_DOWN:
            direction[1] += 1
        if key_pressed == pygame.K_LEFT:
            direction[0] -= 1
        if key_pressed == pygame.K_RIGHT:
            direction[0] += 1

        return tuple(direction)
    
    def is_key_pressed(self, key):
        return key in self.keys_pressed