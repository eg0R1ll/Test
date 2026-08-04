# built-in
from random import randint

# external
import pygame

# customs
import config
from config import screen, clock

import command_handler
import features

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

pygame.init()

pygame.display.set_caption("main")

console_status = True

font = pygame.font.Font(None, 24)

config.font_pub = pygame.font.Font(None, 24) # bug

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -



def input_console(event): 
    
    #
    if event.key == pygame.K_RETURN:   
        if config.console_text:
            command_handler.command_handler(config.console_text.split())
    #

    elif event.key == pygame.K_BACKSPACE:
        config.console_text = config.console_text[:-1]

    #
    else:
        config.console_text += event.unicode



def console_draw(screen, font):
    console_pos = (screen.get_width() / 2 - config.console_res[0] / 2, screen.get_height() / 2 - config.console_res[1] / 2) # center

    # Отрисовка фона консоли
    console_window = pygame.Surface(config.console_res, pygame.SRCALPHA)
    console_window.fill((0,0,0,64))
    screen.blit(console_window, (console_pos))
    
    # Отрисовка лога
    for i, line in enumerate(config.console_log[-config.console_res[1] // 30 + 1:]): # кол-во отображаемых строк в зависимости от длинны окна консоли по Oy
        text_surf = font.render(line, True, (255, 255, 255))
        screen.blit(text_surf, (console_pos[0] + 5, console_pos[1] + i * 30 + 5))
    
    # Отрисовка ввода
    input_surf = font.render("> " + config.console_text, True, (0, 200, 0))
    screen.blit(input_surf, (console_pos[0] + 5, console_pos[1] + config.console_res[1] - 20) )



def loading():
    xc = 0
    color = 0
    while xc < 1900 and config.game_status:
        pygame.display.update()

        pygame.draw.rect(screen, (color, 0, 0), (xc, 200, 20, 40))
        pygame.draw.rect(screen, (0,color, 0), (xc, 400, 20, 40))
        pygame.draw.rect(screen, (0, 0, color), (xc, 600, 20, 40))

        if color < 250:
            color += 2
        xc += 20

        for event in pygame.event.get():
            if event.type == pygame.QUIT: # exit
                pygame.quit()
                config.game_status = False

            if event.type == pygame.KEYDOWN:
                return
            
        clock.tick(config.FPS)

loading()



while config.game_status:

    pygame.display.update()

    screen.fill((10, 10, 10))

    # menu()

    if console_status:
        console_draw(screen, font)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            config.game_status = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_F1:
                console_status = not console_status

            if console_status:
                input_console(event)

    features.draw_fps(config.FPS)
    clock.tick(config.FPS)