import pygame

#main:
screen = pygame.display.set_mode((1600, 900), pygame.RESIZABLE)
clock = pygame.time.Clock()
FPS = 60
game_status = True



#console_handler:
console_res = (800, 600)


console_text = ""
console_log = ["type help for more information"]

help_info = """F1 - open/close console
gv - geometric visualization (esc for close)
anim - animation (esc for close)
exit/quit - close the programm
"""


# features:
draw_fps_counter = False