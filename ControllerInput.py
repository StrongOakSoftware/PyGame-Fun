

import pygame


class ControllerInput:
    def __init__(self):
        self.joysticks = []
        self.init_joysticks()

    def init_joysticks(self):
        pygame.joystick.init()
        for i in range(pygame.joystick.get_count()):
            joystick = pygame.joystick.Joystick(i)
            # joystick.init()
            self.joysticks.append(joystick)

    def get_input(self):
        input_data = {}
        for joystick in self.joysticks:
            input_data[joystick.get_id()] = {
                'axes': [joystick.get_axis(i) for i in range(joystick.get_numaxes())],
                'buttons': [joystick.get_button(i) for i in range(joystick.get_numbuttons())],
                'hats': [joystick.get_hat(i) for i in range(joystick.get_numhats())]
            }
        return input_data