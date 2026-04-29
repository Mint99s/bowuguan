import pygame
from config import *

class DisplayCase:
    def __init__(self, position, color):
        self.color = color
        self.width = 50
        self.height = 50
        
        self.rect = pygame.Rect(position[0], position[1], self.width, self.height)
        
        self.opened = False
        self.has_gem = True
        self.needs_key = False
        self.needs_password = False
        self.password = None
        self.open_animation = 0
        
        try:
            self.sprite = pygame.image.load(DISPLAY_CASE_SPRITE).convert_alpha()
            self.sprite = pygame.transform.scale(self.sprite, (self.width, self.height))
        except:
            self.sprite = None
            
        try:
            self.gem_sprite = pygame.image.load(GEM_SPRITE).convert_alpha()
            self.gem_sprite = pygame.transform.scale(self.gem_sprite, (25, 25))
        except:
            self.gem_sprite = None
            
    def open(self, password=None):
        if self.needs_password and password != self.password:
            return False
            
        self.opened = True
        self.open_animation = 1.0
        return True
        
    def update(self, dt):
        if self.open_animation > 0:
            self.open_animation -= dt * 2
            if self.open_animation < 0:
                self.open_animation = 0
                
    def draw(self, screen):
        if self.sprite:
            screen.blit(self.sprite, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 2)
            
        if self.has_gem and not self.opened:
            gem_rect = self.gem_sprite.get_rect(center=self.rect.center) if self.gem_sprite else pygame.Rect(
                self.rect.centerx - 12, self.rect.centery - 12, 25, 25
            )
            
            if self.gem_sprite:
                screen.blit(self.gem_sprite, gem_rect)
            else:
                pygame.draw.polygon(screen, GEM_COLOR, [
                    (self.rect.centerx, self.rect.centery - 15),
                    (self.rect.centerx + 15, self.rect.centery),
                    (self.rect.centerx, self.rect.centery + 15),
                    (self.rect.centerx - 15, self.rect.centery)
                ])
                
        if self.opened:
            font = pygame.font.Font(None, 24)
            text = font.render("OPEN", True, GREEN)
            text_rect = text.get_rect(center=self.rect.center)
            screen.blit(text, text_rect)
