import pygame
import config
import simple_animations
import geometric_visualization



def command_handler(console_text):
        # комманды консоли:
        if console_text[0] == "clear":
            config.console_log = []

        elif console_text[0] == "exit" or console_text[0] == "quit":
            pygame.quit()
            config.game_status = False
            
        elif console_text[0] == "help":
            config.console_log.extend(config.help_info.split("\n"))
            
        elif console_text[0] == "anim1":
            simple_animations.testFoo1(config.screen)

        elif console_text[0] == "anim2":
            simple_animations.testFoo2(config.screen)

        elif console_text[0] == "gv":
            geometric_visualization.circle_visualization()   
            # geometric_visualization.coordinats()




        elif console_text[0] == "fps":
            if len(console_text) == 2:
                try:
                    config.FPS = int(console_text[1])
                except Exception as e: 
                    config.console_log.append("error: arg FPS must be int")
            else:
                config.draw_fps_counter = not config.draw_fps_counter




        # если это не комманда то просто отоброжаем ввод (console_text) и обнуляем
        else:
            if console_text != "":
                config.console_log.append(config.console_text)
        config.console_text = ""





# IO_console.py
# будет запускаться вторым потоком и будет возможность использовать в любой момент