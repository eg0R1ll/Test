import pygame
import config
from config import screen

def circle_visualization(center = (500,500), r = 100, width = 3, color = (0,0,0)):

    line_x = center[0] + r
    line_y = center[1]

    while config.game_status:
        pygame.display.update()

        screen.fill((100,100,100))
        
        # оси:    
        coordinats(center, (-15, 15), (-10 , 10), 10)

        pygame.draw.line(screen, "gray", (center[0] + r, center[1]), (center[0] + r, line_y), width)

        pygame.draw.line(screen, color, center, (line_x, line_y), width)
        
        line_y -= 1
        if line_y <= center[1] - r:
            line_y += r



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                config.game_status = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:                
                    return

        config.clock.tick(config.FPS)        




def coordinats(center = (500, 500), x_r = (-5, 5), y_r = (-5, 5), one = 50):
    screen.fill((100,100,100))

    # Ox
    pygame.draw.line(screen, "red", (center[0] + x_r[0] * one, center[1]), (center[0] + x_r[1] * one , center[1]), 1)

    for i in range(center[0] + x_r[0] * one, center[0] + x_r[1] * one + one, one):
        pygame.draw.line(screen, "red", (i, center[1] - 3), (i, center[1] + 3), 1)

    # Oy
    pygame.draw.line(screen, "green", (center[0], center[1] + y_r[0] * one), (center[0], center[1] + y_r[1] * one), 1)

    for i in range(center[1] + y_r[0] * one, center[1] + y_r[1] * one + one, one):
        pygame.draw.line(screen, "green", (center[0] - 3, i), (center[0] + 3, i), 1)