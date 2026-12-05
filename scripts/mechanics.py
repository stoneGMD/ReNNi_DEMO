import os
import sys
import time

import config
import pygame

pygame.init()

def animate(y, end_y):
    if y < end_y:
        if y <= 100: y += 10
        elif y <= 200: y +=7
        elif y <= 230: y += 5
        elif y <= 250: y += 3
        elif y <= 270: y += 2
        elif y <= 300: y += 1
        else: y += 1

        if y > end_y:
            y = end_y

    return y


def waitin(end):
    start = pygame.time.get_ticks() / 1000
    while start != end: None
    return True

def btn_border_test(indx):
    if indx < 0:
        indx = 2
    elif indx > 2:
        indx = 0

def animation(video_path, x=1024, y=1024, speed=1.0):
    video = config.Video(video_path, no_audio=True, speed=speed)
    video.resize((x, y))
    return video

def save_settings(music, sounds):
    config.upd.save.write(
        str(music) + ", " + str(sounds),
        config.settings_toggle_path, str,)