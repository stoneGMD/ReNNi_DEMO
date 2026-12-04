from config import pygame, os, sys, time, Video
import config, mechanics
from config import screen, surface, font, assets_dir, clock

def btn_border_test(indx):
    if indx < 0:
        indx = 2
    elif indx > 2:
        indx = 0

def animate(video_path, x=1024, y=1024, speed=1.0):
    video = Video(video_path, no_audio=True, speed=speed)
    video.resize((x, y))
    return video

def save_settings(music, sounds):
    config.upd.save.write(
        str(music) + ", " + str(sounds),
        config.settings_toggle_path, str,)


def game_run():
    current_save_index = config.upd.save.read(config.save_index_path, int)
    music_on, sounds_on = (
        value.strip().lower() == "true"
        for value in config.upd.save.read(config.settings_toggle_path, str).split(","))
    
    icn_path = os.path.join(assets_dir, "image", "another", "icon.png")
    icon = pygame.image.load(icn_path)
    pygame.display.set_icon(icon)
    pygame.display.set_caption("RE:NNI - DEMO")

    key_down = (pygame.K_DOWN, pygame.K_s)
    key_up = (pygame.K_UP, pygame.K_w)
    key_enter = (pygame.K_RETURN, pygame.K_SPACE)

    pygame.init()

    start = pygame.time.get_ticks()
    state = "menu"
    gameplay = "prologue"

    y_exit, y_sett, y_play = 0, 0, 0
    end_y_exit, end_y_sett, end_y_play = 300, 250, 200

    menubg_path = os.path.join(
    assets_dir, "image", "scene", "new_bg.png")
    menu_bg = config.upd.ini.bg(menubg_path, True, 1024, 1024)
    milk_video_path = os.path.join(assets_dir, "animate", "milk.mp4")
    milk_video = animate(milk_video_path, speed=0.7)
    btn_index = 0
    btn_alpha = 0
    
    exit_text = font.render("Exit", True, (255, 255, 255))
    sett_text = font.render("Settings", True, (255, 255, 255))
    play_text = font.render("Play", True, (255, 255, 255))
    music_text = font.render("music: " + str(music_on), True, (255, 255, 255))
    sounds_text = font.render("sounds: " + str(sounds_on), True, (255, 255, 255))
    esc_text = font.render("нажмите Esc чтобы выйти.", True, (255, 255, 255))
        
    current_btn = font.render(">", False, (255, 255, 255))
    current_btn.set_alpha(0)

    while True: 
        now_time = pygame.time.get_ticks() - start
        surface.fill((0, 0, 0))
        
        if btn_alpha != 255: btn_alpha = btn_alpha + 5
        current_btn.set_alpha(btn_alpha)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_settings(music_on, sounds_on)
                config.upd.quitin(current_save_index)

            if event.type == pygame.KEYDOWN:
                if event.key in key_enter:
                    if state == "menu":
                        if btn_index == 0:
                            state = gameplay
                        elif btn_index == 1:
                            state = "settings"
                        elif btn_index == 2:
                            config.upd.quitin(current_save_index)
                    elif state == "settings":
                        if btn_index == 0:
                            sounds_on = not sounds_on
                            save_settings(music_on, sounds_on)
                            sounds_text = font.render(
                                "sounds: " + str(sounds_on), True, (255, 255, 255))
                        elif btn_index == 1:
                            music_on = not music_on
                            save_settings(music_on, sounds_on)
                            music_text = font.render(
                                "music: " + str(music_on), True, (255, 255, 255))
                        elif btn_index == 2:
                            state = "menu"

                if event.key == pygame.K_ESCAPE:
                    if state == "settings":
                        btn_index = 0
                        state = "menu"
                    elif state == gameplay:
                        event.type = pygame.QUIT
                    elif state == "menu":
                        config.upd.quitin(current_save_index)

                if state != gameplay:
                    if event.key in key_down:
                        if btn_index < 2: btn_index += 1
                    if event.key in key_up:
                        if btn_index > 0: btn_index -= 1
                    btn_border_test(btn_index)

        if state == "menu":
            y_exit = mechanics.animate(y_exit, end_y_exit)
            y_sett = mechanics.animate(y_sett, end_y_sett)
            y_play = mechanics.animate(y_play, end_y_play)
            y_btn = 200 + (btn_index * 50)
            surface.blit(menu_bg, (0, 0))
            surface.blit(exit_text, (100, y_exit))
            surface.blit(sett_text, (100, y_sett))
            surface.blit(play_text, (100, y_play))
            surface.blit(current_btn, (80, y_btn))

        elif state == "settings":
            y_btn = 200 + (btn_index * 50)
            surface.blit(menu_bg, (0, 0))
            surface.blit(exit_text, (100, 300))
            surface.blit(music_text, (100, 250))
            surface.blit(sounds_text, (100, 200))
            surface.blit(current_btn, (80, y_btn))
        if state == gameplay:
            if gameplay == "prologue":
                milk_video.draw(surface, (0, 0))
                video_time = pygame.time.get_ticks()
                if video_time >=5000:
                    milk_video.close()
                    surface.blit(esc_text, (250, 200))


        
        screen.blit(surface, (0, 0))
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    game_run()
