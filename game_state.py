class GameState:
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    WIN = "win"
    
    def __init__(self):
        self.current_state = self.PLAYING
        self.previous_state = None
        self.reason = ""
        
    def change_state(self, new_state):
        self.previous_state = self.current_state
        self.current_state = new_state
        
    def game_over(self, reason=""):
        self.reason = reason
        self.change_state(self.GAME_OVER)
        
    def win(self):
        self.change_state(self.WIN)
        
    def pause(self):
        if self.current_state == self.PLAYING:
            self.change_state(self.PAUSED)
            
    def resume(self):
        if self.current_state == self.PAUSED:
            self.current_state = self.previous_state
            
    def is_playing(self):
        return self.current_state == self.PLAYING
        
    def is_paused(self):
        return self.current_state == self.PAUSED
        
    def is_game_over(self):
        return self.current_state == self.GAME_OVER
        
    def is_win(self):
        return self.current_state == self.WIN
