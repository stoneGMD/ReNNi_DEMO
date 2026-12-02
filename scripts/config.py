import os
import sys
import time

import pygame

from save_file import write, read

pygame.init()


class start:
    def __init__(self):
        self.start_time = start_time

    def timer(self):
        global start_time
        start_time = 0
        start_time = time.time()

    def quiting(self, toggle=True):
        if toggle == True:
            # save settings
            # if save_file.index != current_save_file.index:
            # save_file.write(current_index = save_file.index)

            pygame.quit()
            sys.exit()

    class font:
        def __init__(self, font_size, font_path):
            self.font_size = font_size
            self.font_path = font_path

        def font_update(self, font_size, font_path):
            font = pygame.font.Font(self.font_path, self.font_size)
            return font


current_dir = os.path.dirname(os.path.dirname(__file__))
assets_dir = os.path.join(current_dir, "assets")
font_path = os.path.join(assets_dir, "font", "Comic Sans MS Pixel.ttf")
font_size, font_outline_size = 36, 38
font = pygame.font.Font(font_path, font_size)
outline_font = pygame.font.Font(font_path, font_outline_size)
screen = pygame.display.set_mode((1024, 1024))
surface = pygame.surface(screen.get_size())

pygame.display.set_caption("RE:NNI")
icon_path = os.path.join(assets_dir, "image", "another", "icon.png")
icon = pygame.image.load(icon_path)
pygame.display.set_icon(icon)
clock = pygame.time.Clock()