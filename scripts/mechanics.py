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