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
        self.font_small = pygame.font.Font(None, 28)
        self.font_medium = pygame.font.Font(None, 42)
        self.font_large = pygame.font.Font(None, 64)
        self.font_title = pygame.font.Font(None, 80)
        
        self.game_state = GameState()
        self.game_map = GameMap()
        self.timer = GameTimer(GAME_TIME)
        self.inventory = Inventory()
        
        self._initialize_players()
        self._initialize_guards()
        self._initialize_display_cases()
        self._initialize_lasers()
        
        self.particles = []
        self.ui_pulse = 0
        
        self.running = True
        
    def _initialize_players(self):
        self.player1 = Player(PLAYER1_START_POS, PLAYER1_COLOR, "Player 1")
        self.player2 = Player(PLAYER2_START_POS, PLAYER2_COLOR, "Player 2")
        self.players = [self.player1, self.player2]
        
    def _initialize_guards(self):
        self.guards = []
        
        patrol_list = list(GUARD_PATROLS.items())
        
        for i, (pos, points) in enumerate(patrol_list):
            guard = Guard(pos, GUARD_COLOR, points)
            
            if i == 0:
                guard.set_patrol_mode(Guard.PATROL_PATH)
            elif i == 1:
                guard.set_patrol_mode(Guard.PATROL_RANDOM, radius=150)
            else:
                guard.set_patrol_mode(Guard.PATROL_CIRCULAR, radius=100)
                
            self.guards.append(guard)
            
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
                    self._add_interact_particle(self.player1.rect.center)
                if event.key == pygame.K_RETURN:
                    self.player2.interact(self.display_cases, self.lasers, self.inventory)
                    self._add_interact_particle(self.player2.rect.center)
                    
        return True
        
    def _add_interact_particle(self, pos):
        for _ in range(5):
            self.particles.append({
                'x': pos[0],
                'y': pos[1],
                'vx': (random.random() - 0.5) * 100,
                'vy': (random.random() - 0.5) * 100,
                'life': 1.0,
                'color': GOLD
            })
            
    def update(self, dt):
        self.ui_pulse += dt * 3
        
        self._update_particles(dt)
        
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
            
    def _update_particles(self, dt):
        for particle in self.particles[:]:
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            particle['life'] -= dt
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
                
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
            
            self._draw_rope_visual()
            
            for laser in self.lasers:
                laser.draw(self.screen)
                
            for case in self.display_cases:
                case.draw(self.screen)
                
            for guard in self.guards:
                guard.draw(self.screen)
                
            for player in self.players:
                player.draw(self.screen)
                
            self._draw_particles()
            
            self._draw_ui()
            
        elif self.game_state.current_state == GameState.GAME_OVER:
            self._draw_game_over()
            
        elif self.game_state.current_state == GameState.WIN:
            self._draw_win()
            
        pygame.display.flip()
        
    def _draw_rope_visual(self):
        segments = 8
        points = []
        
        for i in range(segments + 1):
            t = i / segments
            x = self.player1.rect.centerx + (self.player2.rect.centerx - self.player1.rect.centerx) * t
            y = self.player1.rect.centery + (self.player2.rect.centery - self.player1.rect.centery) * t
            
            dx = self.player2.rect.centerx - self.player1.rect.centerx
            dy = self.player2.rect.centery - self.player1.rect.centery
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance > MAX_ROPE_LENGTH * 0.7:
                sag = math.sin(t * math.pi) * 10 * (distance - MAX_ROPE_LENGTH * 0.7) / MAX_ROPE_LENGTH
                y += sag
                
            points.append((int(x), int(y)))
            
        if len(points) > 1:
            rope_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            
            for i in range(len(points) - 1):
                alpha = 180 + int(50 * math.sin(self.ui_pulse + i * 0.5))
                pygame.draw.line(rope_surface, (*ORANGE[:3], alpha), 
                                points[i], points[i+1], 4)
                
            self.screen.blit(rope_surface, (0, 0))
            
    def _draw_particles(self):
        for particle in self.particles:
            alpha = int(255 * particle['life'])
            size = int(4 * particle['life'])
            pygame.draw.circle(self.screen, 
                              (*particle['color'][:3], alpha),
                              (int(particle['x']), int(particle['y'])), 
                              size)
                              
    def _draw_ui(self):
        self._draw_ui_panel(10, 10, 180, 50)
        
        time_color = WHITE
        if self.timer.time_left <= 30:
            time_color = RED
            pulse = 0.5 + 0.5 * math.sin(self.ui_pulse * 5)
        elif self.timer.time_left <= 60:
            time_color = YELLOW
            pulse = 1.0
        else:
            pulse = 1.0
            
        time_text = self.font_medium.render(f"{int(self.timer.time_left)}s", True, time_color)
        time_icon = self.font_small.render("TIME:", True, LIGHT_GRAY)
        
        self.screen.blit(time_icon, (20, 20))
        self.screen.blit(time_text, (90, 17))
        
        if self.timer.time_left <= 30:
            warning_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            warning_alpha = int(30 * pulse)
            pygame.draw.rect(warning_surface, (255, 0, 0, warning_alpha), 
                           (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
            self.screen.blit(warning_surface, (0, 0))
            
        gems_collected = sum(1 for case in self.display_cases if case.opened)
        self._draw_ui_panel(SCREEN_WIDTH - 190, 10, 180, 50)
        
        gems_text = self.font_medium.render(f"{gems_collected}/{len(self.display_cases)}", True, GOLD)
        gems_label = self.font_small.render("GEMS:", True, LIGHT_GRAY)
        
        self.screen.blit(gems_label, (SCREEN_WIDTH - 180, 20))
        self.screen.blit(gems_text, (SCREEN_WIDTH - 100, 17))
        
        self._draw_ui_panel(10, 70, 180, 40)
        inv_label = self.font_small.render(f"Inventory: {len(self.inventory.items)} items", True, WHITE)
        self.screen.blit(inv_label, (20, 78))
        
        self._draw_controls_hint()
        
    def _draw_ui_panel(self, x, y, width, height):
        panel_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        pygame.draw.rect(panel_surface, (20, 20, 40, 200), (0, 0, width, height), border_radius=8)
        pygame.draw.rect(panel_surface, (80, 80, 120, 150), (0, 0, width, height), 2, border_radius=8)
        
        self.screen.blit(panel_surface, (x, y))
        
    def _draw_controls_hint(self):
        hint_surface = pygame.Surface((SCREEN_WIDTH, 60), pygame.SRCALPHA)
        hint_surface.fill((0, 0, 0, 128))
        
        p1_text = self.font_small.render("Player 1: WASD to move | E to interact", True, BLUE)
        p2_text = self.font_small.render("Player 2: Arrow keys to move | ENTER to interact", True, RED)
        other_text = self.font_small.render("R to restart | ESC to quit", True, WHITE)
        
        hint_surface.blit(p1_text, (20, 5))
        hint_surface.blit(p2_text, (20, 25))
        hint_surface.blit(other_text, (SCREEN_WIDTH - 250, 15))
        
        self.screen.blit(hint_surface, (0, SCREEN_HEIGHT - 60))
        
    def _draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        title_y = SCREEN_HEIGHT // 2 - 100
        
        title_surface = self.font_title.render("GAME OVER", True, RED)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH//2, top=title_y)
        
        shadow_surface = self.font_title.render("GAME OVER", True, (50, 0, 0))
        shadow_rect = shadow_surface.get_rect(centerx=SCREEN_WIDTH//2 + 3, top=title_y + 3)
        self.screen.blit(shadow_surface, shadow_rect)
        self.screen.blit(title_surface, title_rect)
        
        reason_text = self.font_medium.render(self.game_state.reason, True, WHITE)
        reason_rect = reason_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 90)
        self.screen.blit(reason_text, reason_rect)
        
        restart_text = self.font_small.render("Press R to restart", True, YELLOW)
        quit_text = self.font_small.render("Press ESC to quit", True, GRAY)
        
        restart_rect = restart_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 160)
        quit_rect = quit_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 200)
        
        self.screen.blit(restart_text, restart_rect)
        self.screen.blit(quit_text, quit_rect)
        
    def _draw_win(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 30, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        title_y = SCREEN_HEIGHT // 2 - 80
        
        pulse = 0.8 + 0.2 * math.sin(self.ui_pulse * 3)
        
        title_color = tuple(int(c * pulse) for c in GREEN)
        title_surface = self.font_title.render("YOU WIN!", True, title_color)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH//2, top=title_y)
        
        glow_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for i in range(10):
            size = 5 + i * 2
            alpha = int(30 * (1 - i/10))
            temp_surface = self.font_title.render("YOU WIN!", True, (*GREEN[:3], alpha))
            temp_rect = temp_surface.get_rect(centerx=SCREEN_WIDTH//2 + i, top=title_y + i)
            glow_surface.blit(temp_surface, temp_rect)
        self.screen.blit(glow_surface, (0, 0))
        
        self.screen.blit(title_surface, title_rect)
        
        congrats_text = self.font_medium.render("Successfully stole all gems and escaped!", True, GOLD)
        congrats_rect = congrats_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 90)
        self.screen.blit(congrats_text, congrats_rect)
        
        restart_text = self.font_small.render("Press R to play again", True, YELLOW)
        quit_text = self.font_small.render("Press ESC to quit", True, GRAY)
        
        restart_rect = restart_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 160)
        quit_rect = quit_text.get_rect(centerx=SCREEN_WIDTH//2, top=title_y + 200)
        
        self.screen.blit(restart_text, restart_rect)
        self.screen.blit(quit_text, quit_rect)
        
    def run(self):
        global random
        import random
        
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
