import pygame
import config
from random import randint
import features

def testFoo1(countt = 100, range_x = 1600, range_y = 900, size_start = 10, size_end = 100):
    figures = []
    config.screen.fill((0,0,0))
    while config.game_status:
        pygame.display.update()

        figures.append(pygame.rect.Rect(randint(0, range_x), randint(0, range_y), 
        randint(size_start, size_end), randint(size_start, size_end)))
   
        for rect in figures:
            pygame.draw.rect(config.screen, (randint(0,255), randint(0,255), randint(0,255)), rect, 3)

        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                config.game_status = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:                
                    return
                
        #pygame.font.Font.render()
        config.screen.blit(config.font_pub.render(str(len(figures)), True, "white", (0,0,0)), (0, 30))
        features.draw_fps()
        config.clock.tick(config.FPS)        




def testFoo2(countt = 100, range_x = 1600, range_y = 900, size_start = 10, size_end = 100):
    figures = []
    config.screen.fill((0,0,0))
    while config.game_status:
        pygame.display.update()

        figures.append(pygame.Surface((50,50)))
        
        for rect in figures:
            rect.fill(((randint(0,255), randint(0,255), randint(0,255))))
            config.screen.blit(rect, (randint(0, range_x), randint(0, range_y)))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                config.game_status = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:                
                    return
                
        #pygame.font.Font.render()
        config.screen.blit(config.font_pub.render(str(len(figures)), True, "white", (0,0,0)), (0, 30))
        features.draw_fps()
        config.clock.tick(config.FPS)   