import pygame
import config

def draw_fps(FPS = config.FPS, coord = (0, 0)):
    config.FPS = FPS
    if config.draw_fps_counter:    
        fps = str(round(config.clock.get_fps(), 1))
        fps_text = config.font_pub.render(fps, True, "white", "black")
        config.screen.blit(fps_text, coord)
