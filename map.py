import pygame
from config import *

class GameMap:
    def __init__(self):
        self.width = SCREEN_WIDTH // TILE_SIZE
        self.height = SCREEN_HEIGHT // TILE_SIZE
        
        self.map_data = self._generate_map()
        self.exit_positions = self._find_exit_positions()
        
        try:
            self.wall_sprite = pygame.image.load(MAP_SPRITE).convert_alpha()
            self.wall_sprite = pygame.transform.scale(self.wall_sprite, (TILE_SIZE, TILE_SIZE))
        except:
            self.wall_sprite = None
            
    def _generate_map(self):
        map_data = [[0 for _ in range(self.width)] for _ in range(self.height)]
        
        for x in range(self.width):
            map_data[0][x] = 1
            map_data[self.height - 1][x] = 1
            
        for y in range(self.height):
            map_data[y][0] = 1
            map_data[y][self.width - 1] = 1
            
        wall_segments = [
            (5, 2, 5, 10),
            (10, 5, 15, 5),
            (15, 10, 15, 18),
            (20, 2, 20, 8),
            (25, 8, 28, 8),
            (5, 15, 8, 15),
            (10, 18, 15, 18),
            (22, 12, 22, 16)
        ]
        
        for x1, y1, x2, y2 in wall_segments:
            if x1 == x2:
                for y in range(y1, y2 + 1):
                    if 0 <= y < self.height:
                        map_data[y][x1] = 1
            else:
                for x in range(x1, x2 + 1):
                    if 0 <= x < self.width:
                        map_data[y1][x] = 1
                        
        exit_x = self.width - 2
        exit_y = self.height - 2
        map_data[exit_y][exit_x] = 2
        map_data[exit_y - 1][exit_x] = 2
        map_data[exit_y][exit_x - 1] = 2
        
        return map_data
        
    def _find_exit_positions(self):
        exits = []
        for y in range(self.height):
            for x in range(self.width):
                if self.map_data[y][x] == 2:
                    exits.append((x * TILE_SIZE + TILE_SIZE//2, y * TILE_SIZE + TILE_SIZE//2))
        return exits
        
    def is_wall(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.map_data[y][x] == 1
        return True
        
    def is_at_exit(self, pos):
        for exit_pos in self.exit_positions:
            dx = abs(pos[0] - exit_pos[0])
            dy = abs(pos[1] - exit_pos[1])
            if dx < TILE_SIZE and dy < TILE_SIZE:
                return True
        return False
        
    def draw(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                
                if self.map_data[y][x] == 0:
                    pygame.draw.rect(screen, FLOOR_COLOR, rect)
                    pygame.draw.rect(screen, DARK_GRAY, rect, 1)
                elif self.map_data[y][x] == 1:
                    if self.wall_sprite:
                        screen.blit(self.wall_sprite, rect)
                    else:
                        pygame.draw.rect(screen, WALL_COLOR, rect)
                        pygame.draw.rect(screen, BLACK, rect, 1)
                elif self.map_data[y][x] == 2:
                    pygame.draw.rect(screen, EXIT_COLOR, rect)
                    pygame.draw.rect(screen, BLACK, rect, 1)
                    
                    font = pygame.font.Font(None, 20)
                    text = font.render("EXIT", True, BLACK)
                    text_rect = text.get_rect(center=rect.center)
                    screen.blit(text, text_rect)
