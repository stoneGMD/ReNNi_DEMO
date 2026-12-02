import sys
import time

import config
import pygame

pygame.init()

start_time = 0
start_time = time.time()
pygame_start_time = pygame.time.get_ticks()
walk_allow = False
state = "intro"
# all state: intro, menu, settings, gameplay
# if state == gameplay:
# NOW VARIABLE "STATE" IS "GAMEPLAY"!
# if gameplay == prologue:...
# if gameplay ==...


def keydown(keyb, state):
    if state == "menu":
        current_button_index = 0
        if keyb == "w":
            current_button_index -= 1
            return current_button_index
        elif keyb == "s":
            current_button_index += 1
            return current_button_index
        if current_button_index < 0:
            current_button_index = 3
        elif current_button_index > 3:
            current_button_index = 0


def game():
    if state == "intro":
        state = "menu"
    if state == "menu":
        surface.blit()

def RUN():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w or pygame.K_UP:
                    keydown("w", state)

                elif event.key == pygame.K_s or pygame.K_DOWN:
                    keydown("s", state)

                elif event.key == pygame.K_a or pygame.K_LEFT:
                    keydown("a", state)

                elif event.key == pygame.K_d or pygame.K_RIGHT:
                    keydown("d", state)
                else:
                    pass
        pygame.display.flip()
        config.clock.tick(60)


RUN()
