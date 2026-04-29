import pygame
from config import *

class GameTimer:
    def __init__(self, total_time):
        self.total_time = total_time
        self.time_left = total_time
        self.paused = False
        
    def update(self, dt):
        if not self.paused:
            self.time_left -= dt
            if self.time_left < 0:
                self.time_left = 0
                
    def pause(self):
        self.paused = True
        
    def resume(self):
        self.paused = False
        
    def is_expired(self):
        return self.time_left <= 0
        
    def draw(self, screen, x, y):
        font = pygame.font.Font(None, 48)
        
        time_text = f"{int(self.time_left)}"
        if self.time_left <= 30:
            color = RED
        elif self.time_left <= 60:
            color = YELLOW
        else:
            color = WHITE
            
        text = font.render(f"Time: {time_text}s", True, color)
        screen.blit(text, (x, y))
