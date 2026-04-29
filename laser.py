import pygame
import math
from config import *

class Laser:
    def __init__(self, start_pos, end_pos, on_cycle=2000, off_cycle=1000):
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.on_cycle = on_cycle
        self.off_cycle = off_cycle
        
        self.active = True
        self.timer = 0
        self.current_cycle = on_cycle
        
        self.width = 4
        self.color = LASER_COLOR
        self.pulse_intensity = 0
        
    def update(self, dt=0.016):
        self.timer += dt * 1000
        
        if self.timer >= self.current_cycle:
            self.active = not self.active
            self.timer = 0
            self.current_cycle = self.on_cycle if self.active else self.off_cycle
            
        if self.active:
            self.pulse_intensity = (self.pulse_intensity + 0.1) % (2 * math.pi)
            
    def check_collision(self, player):
        if not self.active:
            return False
            
        rect = player.rect
        
        return self._line_rect_intersect(
            self.start_pos[0], self.start_pos[1],
            self.end_pos[0], self.end_pos[1],
            rect.left, rect.top, rect.width, rect.height
        )
        
    def _line_rect_intersect(self, x1, y1, x2, y2, rx, ry, rw, rh):
        if self._point_in_rect(x1, y1, rx, ry, rw, rh) or self._point_in_rect(x2, y2, rx, ry, rw, rh):
            return True
            
        left = self._line_intersect(x1, y1, x2, y2, rx, ry, rx, ry + rh)
        right = self._line_intersect(x1, y1, x2, y2, rx + rw, ry, rx + rw, ry + rh)
        top = self._line_intersect(x1, y1, x2, y2, rx, ry, rx + rw, ry)
        bottom = self._line_intersect(x1, y1, x2, y2, rx, ry + rh, rx + rw, ry + rh)
        
        return left or right or top or bottom
        
    def _point_in_rect(self, x, y, rx, ry, rw, rh):
        return rx <= x <= rx + rw and ry <= y <= ry + rh
        
    def _line_intersect(self, x1, y1, x2, y2, x3, y3, x4, y4):
        den = (y4 - y3) * (x2 - x1) - (x4 - x3) * (y2 - y1)
        if den == 0:
            return False
            
        ua = ((x4 - x3) * (y1 - y3) - (y4 - y3) * (x1 - x3)) / den
        ub = ((x2 - x1) * (y1 - y3) - (y2 - y1) * (x1 - x3)) / den
        
        return 0 <= ua <= 1 and 0 <= ub <= 1
        
    def draw(self, screen):
        if not self.active:
            pygame.draw.line(screen, DARK_GRAY, self.start_pos, self.end_pos, 1)
            return
            
        pulse_factor = 0.8 + 0.2 * math.sin(self.pulse_intensity)
        color_with_alpha = (
            int(self.color[0] * pulse_factor),
            int(self.color[1] * pulse_factor),
            int(self.color[2] * pulse_factor)
        )
        
        glow_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        glow_color = (*self.color[:3], 50)
        pygame.draw.line(glow_surface, glow_color, self.start_pos, self.end_pos, self.width + 8)
        screen.blit(glow_surface, (0, 0))
        
        pygame.draw.line(screen, color_with_alpha, self.start_pos, self.end_pos, self.width)
