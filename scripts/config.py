import time
import sys
import os

import json

import pygame

from pyvidplayer2 import Video
from keyboard import add_hotkey
from keyboard import wait

import mechanics

pygame.init()

WIDTH, HEIGHT = 1024, 1024
save_last_write = 0
gameplay_play = False
start = pygame.time.get_ticks()
absolute_dir = os.path.dirname(os.path.dirname(__file__)) # dirname - 1 dir up
save_dir = os.path.join(absolute_dir, "save_data")
save_index_path = os.path.join(save_dir, "my_save.txt")
settings_toggle_path = os.path.join(save_dir, "settings.txt")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
surface = pygame.Surface((1024, 1024), pygame.SRCALPHA) 
clock = pygame.time.Clock()
current_dir = os.path.join(__file__) 
absolute_dir = os.path.dirname(os.path.dirname(current_dir)) # dirname - 1 dir up 
assets_dir = os.path.join(absolute_dir, "assets")

class upd:
    class save:
        def write(data, path, data_type):
            with open(path, "w") as f:
                if data_type == int:
                    f.write(int(data))
                elif data_type == str:
                    f.write(str(data))
                elif data_type == list:
                    json.dump(data, f)
                elif data_type == dict:
                    json.dump(data, f)

        def read(path, data_type):
            with open(path, "r") as f:
                if data_type == int:
                    return str(int(f.read()))
                elif data_type == str:
                    return f.read()
                elif data_type == list:
                    return json.load(f)
                elif data_type == dict:
                    return json.load(f)

    class ini:
        def Ffont(font_size, font_path=None):
            if font_path==None:
                font_path=os.path.join(assets_dir, "font", "Comic Sans MS Pixel.ttf")
            font = pygame.font.Font(font_path, font_size)
            return font

        def bg(bg_path, scale, x, y):
            orig_bg = pygame.image.load(bg_path)
            if scale == True:
                now_bg = pygame.transform.scale(orig_bg, (x, y))
            else:
                now_bg = orig_bg
            return now_bg

        def fast_blur(image, factor=0.05):
            w, h = surface.get_size()
            small = pygame.transform.smoothscale(image, (int(w * factor), int(h * factor)))
            return pygame.transform.smoothscale(small, (w, h))
    
    global font
    font = ini.Ffont(48)

    def quuit(): 
        pygame.quit()
        sys.exit()