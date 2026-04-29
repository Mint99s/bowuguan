import pygame
from config import *

class Inventory:
    def __init__(self):
        self.items = []
        self.max_items = 10
        
    def add_item(self, item):
        if len(self.items) < self.max_items:
            self.items.append(item)
            return True
        return False
        
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            return True
        return False
        
    def has_item(self, item):
        return item in self.items
        
    def draw(self, screen, x, y):
        font = pygame.font.Font(None, 28)
        title = font.render("Inventory:", True, WHITE)
        screen.blit(title, (x, y))
        
        for i, item in enumerate(self.items):
            item_text = font.render(f"- {item}", True, WHITE)
            screen.blit(item_text, (x, y + 30 + i * 25))
