import pygame
import math
from config import *

class Player:
    def __init__(self, start_pos, color, name):
        self.name = name
        self.color = color
        self.width = 32
        self.height = 32
        
        self.rect = pygame.Rect(start_pos[0], start_pos[1], self.width, self.height)
        
        self.vx = 0
        self.vy = 0
        self.friction = PLAYER_FRICTION
        self.speed = PLAYER_SPEED
        
        self.carrying_gem = False
        self.has_key = False
        self.has_laser_disabler = False
        
        try:
            self.sprite = pygame.image.load(PLAYER1_SPRITE if name == "Player 1" else PLAYER2_SPRITE).convert_alpha()
            self.sprite = pygame.transform.scale(self.sprite, (self.width, self.height))
        except:
            self.sprite = None
            
    def handle_input(self, keys, key_map):
        if keys[key_map['up']]:
            self.vy -= self.speed * 0.1
        if keys[key_map['down']]:
            self.vy += self.speed * 0.1
        if keys[key_map['left']]:
            self.vx -= self.speed * 0.1
        if keys[key_map['right']]:
            self.vx += self.speed * 0.1
            
    def update(self, dt, game_map):
        self.vx *= self.friction
        self.vy *= self.friction
        
        max_speed = self.speed * dt
        speed = math.sqrt(self.vx**2 + self.vy**2)
        if speed > max_speed:
            self.vx = (self.vx / speed) * max_speed
            self.vy = (self.vy / speed) * max_speed
            
        old_x = self.rect.x
        old_y = self.rect.y
        
        self.rect.x += self.vx
        if self._check_wall_collision(game_map):
            self.rect.x = old_x
            self.vx = 0
            
        self.rect.y += self.vy
        if self._check_wall_collision(game_map):
            self.rect.y = old_y
            self.vy = 0
            
    def _check_wall_collision(self, game_map):
        if not game_map:
            return False
            
        tile_x1 = self.rect.left // TILE_SIZE
        tile_x2 = self.rect.right // TILE_SIZE
        tile_y1 = self.rect.top // TILE_SIZE
        tile_y2 = self.rect.bottom // TILE_SIZE
        
        for y in range(tile_y1, tile_y2 + 1):
            for x in range(tile_x1, tile_x2 + 1):
                if game_map.is_wall(x, y):
                    return True
        return False
        
    def interact(self, display_cases, lasers, inventory):
        for case in display_cases:
            if self.rect.colliderect(case.rect) and not case.opened:
                if case.needs_key and self.has_key:
                    case.open()
                    if case.has_gem:
                        self.carrying_gem = True
                        inventory.add_item("Gem")
                elif case.needs_password:
                    pass
                elif not case.needs_key and not case.needs_password:
                    case.open()
                    if case.has_gem:
                        self.carrying_gem = True
                        inventory.add_item("Gem")
                        
        for laser in lasers:
            if self.has_laser_disabler:
                pass
                
    def draw(self, screen):
        if self.sprite:
            screen.blit(self.sprite, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            
        font = pygame.font.Font(None, 20)
        text = font.render(self.name, True, WHITE)
        text_rect = text.get_rect(centerx=self.rect.centerx, top=self.rect.bottom + 2)
        screen.blit(text, text_rect)
        
    def get_position(self):
        return (self.rect.centerx, self.rect.centery)
