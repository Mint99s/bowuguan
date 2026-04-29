import pygame
import math
import random
from config import *

class Guard:
    PATROL_PATH = 0
    PATROL_RANDOM = 1
    PATROL_CIRCULAR = 2
    
    STATE_MOVING = 0
    STATE_PAUSED = 1
    STATE_LOOKING_AROUND = 2
    
    def __init__(self, start_pos, color, patrol_points):
        self.color = color
        self.width = 32
        self.height = 32
        
        self.rect = pygame.Rect(start_pos[0], start_pos[1], self.width, self.height)
        self.start_pos = start_pos
        
        self.patrol_points = patrol_points
        self.current_patrol_index = 0
        self.patrol_direction = 1
        
        self.patrol_mode = self.PATROL_PATH
        self.patrol_radius = 100
        
        self.state = self.STATE_MOVING
        self.state_timer = 0
        self.pause_duration = 2.0
        self.look_duration = 1.5
        
        self.speed = 70
        self.detection_radius = 90
        self.detection_angle = math.radians(70)
        
        self.facing_angle = 0
        self.look_angle_offset = 0
        self.look_direction = 1
        
        self.alert_level = 0
        self.alert_timer = 0
        
        try:
            self.sprite = pygame.image.load(GUARD_SPRITE).convert_alpha()
            self.sprite = pygame.transform.scale(self.sprite, (self.width, self.height))
        except:
            self.sprite = None
            
    def set_patrol_mode(self, mode, radius=100):
        self.patrol_mode = mode
        self.patrol_radius = radius
        
    def update(self, dt, game_map):
        self.state_timer += dt
        
        if self.alert_level > 0:
            self.alert_timer += dt
            if self.alert_timer > 3.0:
                self.alert_level = 0
                self.alert_timer = 0
        
        if self.state == self.STATE_PAUSED:
            if self.state_timer >= self.pause_duration:
                self.state = self.STATE_MOVING
                self.state_timer = 0
            return
            
        if self.state == self.STATE_LOOKING_AROUND:
            self.look_angle_offset += self.look_direction * 2.0 * dt
            if abs(self.look_angle_offset) > math.radians(45):
                self.look_direction *= -1
                
            if self.state_timer >= self.look_duration:
                self.state = self.STATE_MOVING
                self.state_timer = 0
                self.look_angle_offset = 0
            return
            
        if self.patrol_mode == self.PATROL_PATH:
            self._update_path_patrol(dt, game_map)
        elif self.patrol_mode == self.PATROL_RANDOM:
            self._update_random_patrol(dt, game_map)
        elif self.patrol_mode == self.PATROL_CIRCULAR:
            self._update_circular_patrol(dt, game_map)
            
    def _update_path_patrol(self, dt, game_map):
        if len(self.patrol_points) < 2:
            return
            
        target_point = self.patrol_points[self.current_patrol_index]
        
        dx = target_point[0] - self.rect.centerx
        dy = target_point[1] - self.rect.centery
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 5:
            target_angle = math.atan2(dy, dx)
            angle_diff = target_angle - self.facing_angle
            while angle_diff > math.pi:
                angle_diff -= 2 * math.pi
            while angle_diff < -math.pi:
                angle_diff += 2 * math.pi
                
            turn_speed = 3.0
            self.facing_angle += angle_diff * min(1.0, turn_speed * dt)
            
            move_x = (dx / distance) * self.speed * dt
            move_y = (dy / distance) * self.speed * dt
            
            old_x = self.rect.x
            old_y = self.rect.y
            
            self.rect.x += move_x
            if self._check_wall_collision(game_map):
                self.rect.x = old_x
                self._random_state_change()
                
            self.rect.y += move_y
            if self._check_wall_collision(game_map):
                self.rect.y = old_y
                self._random_state_change()
        else:
            self.current_patrol_index = (self.current_patrol_index + self.patrol_direction) % len(self.patrol_points)
            
            if self.current_patrol_index == len(self.patrol_points) - 1:
                self.patrol_direction = -1
            elif self.current_patrol_index == 0:
                self.patrol_direction = 1
                
            self._random_state_change()
            
    def _update_random_patrol(self, dt, game_map):
        if not hasattr(self, 'random_target') or self.random_target is None:
            self._generate_random_target()
            
        dx = self.random_target[0] - self.rect.centerx
        dy = self.random_target[1] - self.rect.centery
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 10:
            target_angle = math.atan2(dy, dx)
            angle_diff = target_angle - self.facing_angle
            while angle_diff > math.pi:
                angle_diff -= 2 * math.pi
            while angle_diff < -math.pi:
                angle_diff += 2 * math.pi
                
            turn_speed = 2.0
            self.facing_angle += angle_diff * min(1.0, turn_speed * dt)
            
            move_x = (dx / distance) * self.speed * 0.8 * dt
            move_y = (dy / distance) * self.speed * 0.8 * dt
            
            old_x = self.rect.x
            old_y = self.rect.y
            
            self.rect.x += move_x
            if self._check_wall_collision(game_map):
                self.rect.x = old_x
                self.random_target = None
                
            self.rect.y += move_y
            if self._check_wall_collision(game_map):
                self.rect.y = old_y
                self.random_target = None
        else:
            self._random_state_change()
            self.random_target = None
            
    def _update_circular_patrol(self, dt, game_map):
        if not hasattr(self, 'circle_angle'):
            self.circle_angle = 0
            
        self.circle_angle += 0.5 * dt
        
        target_x = self.start_pos[0] + math.cos(self.circle_angle) * self.patrol_radius
        target_y = self.start_pos[1] + math.sin(self.circle_angle) * self.patrol_radius
        
        dx = target_x - self.rect.centerx
        dy = target_y - self.rect.centery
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
                
    def _generate_random_target(self):
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(50, self.patrol_radius)
        
        target_x = self.start_pos[0] + math.cos(angle) * distance
        target_y = self.start_pos[1] + math.sin(angle) * distance
        
        target_x = max(TILE_SIZE, min(SCREEN_WIDTH - TILE_SIZE - self.width, target_x))
        target_y = max(TILE_SIZE, min(SCREEN_HEIGHT - TILE_SIZE - self.height, target_y))
        
        self.random_target = (target_x, target_y)
        
    def _random_state_change(self):
        rand = random.random()
        if rand < 0.3:
            self.state = self.STATE_PAUSED
            self.state_timer = 0
            self.pause_duration = random.uniform(1.0, 3.0)
        elif rand < 0.5:
            self.state = self.STATE_LOOKING_AROUND
            self.state_timer = 0
            self.look_duration = random.uniform(1.0, 2.0)
            self.look_direction = 1 if random.random() > 0.5 else -1
            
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
        current_facing = self.facing_angle + self.look_angle_offset
        
        angle_diff = abs(player_angle - current_facing)
        if angle_diff > math.pi:
            angle_diff = 2 * math.pi - angle_diff
            
        if angle_diff > self.detection_angle:
            if distance < self.detection_radius * 0.5:
                if random.random() < 0.1:
                    self.alert_level = 1
            return False
            
        self.alert_level = 2
        return True
        
    def draw(self, screen):
        current_facing = self.facing_angle + self.look_angle_offset
        
        if self.sprite:
            rotated_sprite = pygame.transform.rotate(self.sprite, math.degrees(-current_facing))
            new_rect = rotated_sprite.get_rect(center=self.rect.center)
            screen.blit(rotated_sprite, new_rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            
            end_x = self.rect.centerx + math.cos(current_facing) * 40
            end_y = self.rect.centery + math.sin(current_facing) * 40
            pygame.draw.line(screen, YELLOW, self.rect.center, (end_x, end_y), 3)
            
        view_cone_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        
        if self.alert_level == 2:
            cone_color = (255, 0, 0, 80)
        elif self.alert_level == 1:
            cone_color = (255, 200, 0, 60)
        else:
            cone_color = (255, 255, 0, 40)
        
        points = [self.rect.center]
        
        for i in range(-int(math.degrees(self.detection_angle)), int(math.degrees(self.detection_angle)) + 1, 5):
            angle = current_facing + math.radians(i)
            x = self.rect.centerx + math.cos(angle) * self.detection_radius
            y = self.rect.centery + math.sin(angle) * self.detection_radius
            points.append((x, y))
            
        if len(points) > 2:
            pygame.draw.polygon(view_cone_surface, cone_color, points)
            
        screen.blit(view_cone_surface, (0, 0))
        
        self._draw_state_indicator(screen, current_facing)
        
    def _draw_state_indicator(self, screen, current_facing):
        if self.state == self.STATE_PAUSED:
            pygame.draw.circle(screen, BLUE, 
                              (self.rect.centerx, self.rect.top - 10), 5)
        elif self.state == self.STATE_LOOKING_AROUND:
            end_x = self.rect.centerx + math.cos(current_facing) * 50
            end_y = self.rect.centery + math.sin(current_facing) * 50
            pygame.draw.line(screen, CYAN, self.rect.center, (end_x, end_y), 2)
            
            look_end_x = self.rect.centerx + math.cos(current_facing + self.look_angle_offset) * 45
            look_end_y = self.rect.centery + math.sin(current_facing + self.look_angle_offset) * 45
            pygame.draw.circle(screen, CYAN, (int(look_end_x), int(look_end_y)), 4)
