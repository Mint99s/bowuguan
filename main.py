import pygame
import sys
import math
from config import *
from player import Player
from security import Guard
from display_case import DisplayCase
from laser import Laser
from inventory import Inventory
from timer import GameTimer
from map import GameMap
from game_state import GameState
from asset_generator import generate_all_assets

class MuseumHeistGame:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        generate_all_assets()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Museum Heist - Dual Player")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        
        self.game_state = GameState()
        self.game_map = GameMap()
        self.timer = GameTimer(GAME_TIME)
        self.inventory = Inventory()
        
        self._initialize_players()
        self._initialize_guards()
        self._initialize_display_cases()
        self._initialize_lasers()
        
        self.running = True
        
    def _initialize_players(self):
        self.player1 = Player(PLAYER1_START_POS, PLAYER1_COLOR, "Player 1")
        self.player2 = Player(PLAYER2_START_POS, PLAYER2_COLOR, "Player 2")
        self.players = [self.player1, self.player2]
        
    def _initialize_guards(self):
        self.guards = []
        for pos in GUARD_PATROLS:
            self.guards.append(Guard(pos, GUARD_COLOR, GUARD_PATROLS[pos]))
            
    def _initialize_display_cases(self):
        self.display_cases = []
        for pos in DISPLAY_CASE_POSITIONS:
            self.display_cases.append(DisplayCase(pos, DISPLAY_CASE_COLOR))
            
    def _initialize_lasers(self):
        self.lasers = []
        for laser_config in LASER_CONFIGS:
            self.lasers.append(Laser(
                laser_config['start'],
                laser_config['end'],
                laser_config.get('on_cycle', 2000),
                laser_config.get('off_cycle', 1000)
            ))
            
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return False
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    return False
                    
                if event.key == pygame.K_e:
                    self.player1.interact(self.display_cases, self.lasers, self.inventory)
                if event.key == pygame.K_RETURN:
                    self.player2.interact(self.display_cases, self.lasers, self.inventory)
                    
        return True
        
    def update(self, dt):
        if self.game_state.current_state == GameState.PLAYING:
            self.timer.update(dt)
            
            if self.timer.time_left <= 0:
                self.game_state.game_over("Time's up! Security arrived.")
                return
                
            keys = pygame.key.get_pressed()
            
            self.player1.handle_input(keys, {
                'up': pygame.K_w,
                'down': pygame.K_s,
                'left': pygame.K_a,
                'right': pygame.K_d
            })
            
            self.player2.handle_input(keys, {
                'up': pygame.K_UP,
                'down': pygame.K_DOWN,
                'left': pygame.K_LEFT,
                'right': pygame.K_RIGHT
            })
            
            self.player1.update(dt, self.game_map)
            self.player2.update(dt, self.game_map)
            
            self._apply_elastic_force()
            
            for guard in self.guards:
                guard.update(dt, self.game_map)
                if guard.detect_player(self.player1) or guard.detect_player(self.player2):
                    self.game_state.game_over("You were caught by security!")
                    return
                    
            for laser in self.lasers:
                laser.update(dt)
                if laser.active:
                    if laser.check_collision(self.player1) or laser.check_collision(self.player2):
                        self.game_state.game_over("You triggered the laser alarm!")
                        return
                        
            for case in self.display_cases:
                case.update(dt)
                
            self._check_win_condition()
            
        elif self.game_state.current_state == GameState.GAME_OVER:
            pass
            
        elif self.game_state.current_state == GameState.WIN:
            pass
            
    def _apply_elastic_force(self):
        dx = self.player2.rect.x - self.player1.rect.x
        dy = self.player2.rect.y - self.player1.rect.y
        distance = (dx**2 + dy**2)**0.5
        
        if distance > MAX_ROPE_LENGTH:
            angle = math.atan2(dy, dx)
            
            excess = distance - MAX_ROPE_LENGTH
            force = excess * ROPE_ELASTICITY
            
            self.player1.vx += math.cos(angle) * force * 0.1
            self.player1.vy += math.sin(angle) * force * 0.1
            self.player2.vx -= math.cos(angle) * force * 0.1
            self.player2.vy -= math.sin(angle) * force * 0.1
            
    def _check_win_condition(self):
        all_gems_collected = all(case.opened for case in self.display_cases)
        
        at_exit = (self.game_map.is_at_exit(self.player1.rect.center) and 
                   self.game_map.is_at_exit(self.player2.rect.center))
                   
        if all_gems_collected and at_exit:
            self.game_state.win()
            
    def render(self):
        self.screen.fill(BLACK)
        
        if self.game_state.current_state == GameState.PLAYING:
            self.game_map.draw(self.screen)
            
            for laser in self.lasers:
                laser.draw(self.screen)
                
            for case in self.display_cases:
                case.draw(self.screen)
                
            for guard in self.guards:
                guard.draw(self.screen)
                
            self._draw_rope()
            
            for player in self.players:
                player.draw(self.screen)
                
            self._draw_ui()
            
        elif self.game_state.current_state == GameState.GAME_OVER:
            self._draw_game_over()
            
        elif self.game_state.current_state == GameState.WIN:
            self._draw_win()
            
        pygame.display.flip()
        
    def _draw_rope(self):
        pygame.draw.line(self.screen, ROPE_COLOR, 
                        self.player1.rect.center, 
                        self.player2.rect.center, 3)
                        
    def _draw_ui(self):
        timer_text = self.font.render(f"Time: {int(self.timer.time_left)}s", True, WHITE)
        self.screen.blit(timer_text, (10, 10))
        
        gems_collected = sum(1 for case in self.display_cases if case.opened)
        gems_text = self.font.render(f"Gems: {gems_collected}/{len(self.display_cases)}", True, WHITE)
        self.screen.blit(gems_text, (SCREEN_WIDTH - 150, 10))
        
        inventory_text = self.font.render(f"Inventory: {len(self.inventory.items)} items", True, WHITE)
        self.screen.blit(inventory_text, (10, 50))
        
    def _draw_game_over(self):
        game_over_text = self.font.render("GAME OVER", True, RED)
        reason_text = self.font.render(self.game_state.reason, True, WHITE)
        restart_text = self.font.render("Press R to restart or ESC to quit", True, WHITE)
        
        self.screen.blit(game_over_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 - 50))
        self.screen.blit(reason_text, (SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2))
        self.screen.blit(restart_text, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2 + 50))
        
    def _draw_win(self):
        win_text = self.font.render("YOU WIN!", True, GREEN)
        restart_text = self.font.render("Press R to restart or ESC to quit", True, WHITE)
        
        self.screen.blit(win_text, (SCREEN_WIDTH//2 - 70, SCREEN_HEIGHT//2 - 25))
        self.screen.blit(restart_text, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2 + 25))
        
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            if not self.handle_events():
                break
                
            keys = pygame.key.get_pressed()
            if keys[pygame.K_r]:
                self._restart()
                
            self.update(dt)
            self.render()
            
        pygame.quit()
        sys.exit()
        
    def _restart(self):
        self.__init__()

if __name__ == "__main__":
    game = MuseumHeistGame()
    game.run()
