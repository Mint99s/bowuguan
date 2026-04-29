import pygame
import math
from config import *

class Guard:
    def __init__(self, start_pos, color, patrol_points):
        self.color = color
        self.width = 32
        self.height = 32
        
        self.rect = pygame.Rect(start_pos[0], start_pos[1], self.width, self.height)
        
        self.patrol_points = patrol_points
        self.current_patrol_index = 0
        self.patrol_direction = 1
        
        self.speed = 80
        self.detection_radius = 80
        self.detection_angle = math.radians(60)
        
        self.facing_angle = 0
        
        try:
            self.sprite = pygame.image.load(GUARD_SPRITE).convert_alpha()
            self.sprite = pygame.transform.scale(self.sprite, (self.width, self.height))
        except:
            self.sprite = None
            
    def update(self, dt, game_map):
        if len(self.patrol_points) < 2:
            return
            
        target_point = self.patrol_points[self.current_patrol_index]
        
        dx = target_point[0] - self.rect.centerx
        dy = target_point[1] - self.rect.centery
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 5:
            self.facing_angle = math.atan2(dy, dx)
            
            move_x = (dx / distance) * self.speed * dt
            move_y = (dy / distance) * self.speed * dt
            
            old_x = self.rect.x
            old_y = self.rect.y
            
            self.rect.x += move_x
            if self._check_wall_collision(game_map):
                self.rect.x = old_x
                
            self.rect.y += move_y
            if self._check_wall_collision(game_map):
                self.rect.y = old_y
        else:
            self.current_patrol_index = (self.current_patrol_index + self.patrol_direction) % len(self.patrol_points)
            
            if self.current_patrol_index == len(self.patrol_points) - 1:
                self.patrol_direction = -1
            elif self.current_patrol_index == 0:
                self.patrol_direction = 1
                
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
        
    def detect_player(self, player):
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > self.detection_radius:
            return False
            
        player_angle = math.atan2(dy, dx)
        angle_diff = abs(player_angle - self.facing_angle)
        if angle_diff > math.pi:
            angle_diff = 2 * math.pi - angle_diff
            
        if angle_diff > self.detection_angle:
            return False
            
        return True
        
    def draw(self, screen):
        if self.sprite:
            rotated_sprite = pygame.transform.rotate(self.sprite, math.degrees(-self.facing_angle))
            new_rect = rotated_sprite.get_rect(center=self.rect.center)
            screen.blit(rotated_sprite, new_rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            
            end_x = self.rect.centerx + math.cos(self.facing_angle) * 40
            end_y = self.rect.centery + math.sin(self.facing_angle) * 40
            pygame.draw.line(screen, YELLOW, self.rect.center, (end_x, end_y), 3)
            
        view_cone_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        cone_color = (255, 255, 0, 50)
        
        points = [self.rect.center]
        
        for i in range(-int(math.degrees(self.detection_angle)), int(math.degrees(self.detection_angle)) + 1, 5):
            angle = self.facing_angle + math.radians(i)
            x = self.rect.centerx + math.cos(angle) * self.detection_radius
            y = self.rect.centery + math.sin(angle) * self.detection_radius
            points.append((x, y))
            
        if len(points) > 2:
            pygame.draw.polygon(view_cone_surface, cone_color, points)
            
        screen.blit(view_cone_surface, (0, 0))
