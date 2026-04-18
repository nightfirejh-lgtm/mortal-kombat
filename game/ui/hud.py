"""
MORTAL KOMBAT - Sistema de UI (HUD)
Exibe vida, super meter, combo counter, etc
"""

import pygame
from typing import Tuple
from game.enums import GAME_WIDTH, GAME_HEIGHT

class HUD:
    """Head-Up Display que mostra informações dos lutadores"""
    
    def __init__(self, screen_width: int = GAME_WIDTH, screen_height: int = GAME_HEIGHT):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Fonts
        self.font_large = pygame.font.Font(None, 48)
        self.font_normal = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        # Cores
        self.color_hp = (100, 200, 100)
        self.color_super = (255, 200, 100)
        self.color_text = (255, 255, 255)
        self.color_dark = (50, 50, 50)
    
    def draw_health_bar(self, screen: pygame.Surface, fighter, is_player1: bool):
        """
        Desenha a barra de vida de um lutador
        
        Args:
            screen: Surface para desenhar
            fighter: Objeto Fighter
            is_player1: Se é player 1 (à esquerda) ou player 2 (à direita)
        """
        bar_x = 30 if is_player1 else self.screen_width - 230
        bar_y = 30
        bar_width = 200
        bar_height = 30
        
        # Fundo da barra
        pygame.draw.rect(screen, self.color_dark, (bar_x, bar_y, bar_width, bar_height))
        
        # Barra de vida
        health_percentage = max(0, fighter.current_health / fighter.max_health)
        health_width = int(bar_width * health_percentage)
        pygame.draw.rect(screen, self.color_hp, (bar_x, bar_y, health_width, bar_height))
        
        # Borda
        pygame.draw.rect(screen, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Texto de vida
        health_text = f"{int(fighter.current_health)}/{int(fighter.max_health)}"
        text_surface = self.font_small.render(health_text, True, self.color_text)
        text_x = bar_x + (bar_width - text_surface.get_width()) // 2
        text_y = bar_y + (bar_height - text_surface.get_height()) // 2
        screen.blit(text_surface, (text_x, text_y))
    
    def draw_super_meter(self, screen: pygame.Surface, fighter, is_player1: bool):
        """
        Desenha o super meter (3 barras)
        
        Args:
            screen: Surface para desenhar
            fighter: Objeto Fighter
            is_player1: Se é player 1 (à esquerda) ou player 2 (à direita)
        """
        bar_x = 30 if is_player1 else self.screen_width - 230
        bar_y = 70
        bar_width = 200
        bar_height = 15
        
        # 3 barras do super meter
        bar_count = 3
        bar_individual_width = (bar_width - 4) // bar_count
        
        for i in range(bar_count):
            # Posição de cada barra
            x = bar_x + i * (bar_individual_width + 2)
            
            # Fundo
            pygame.draw.rect(screen, self.color_dark, (x, bar_y, bar_individual_width, bar_height))
            
            # Preenchimento
            meter_percentage = max(0, (fighter.super_meter - i) / 1.0)
            if meter_percentage > 0:
                fill_width = int(bar_individual_width * min(1.0, meter_percentage))
                pygame.draw.rect(screen, self.color_super, (x, bar_y, fill_width, bar_height))
            
            # Borda
            pygame.draw.rect(screen, (255, 255, 255), (x, bar_y, bar_individual_width, bar_height), 1)
    
    def draw_combo_counter(self, screen: pygame.Surface, fighter, is_player1: bool):
        """
        Desenha o contador de combo
        
        Args:
            screen: Surface para desenhar
            fighter: Objeto Fighter
            is_player1: Se é player 1 ou player 2
        """
        if fighter.combo_system.combo_count <= 0:
            return
        
        x = self.screen_width // 2
        y = self.screen_height // 2
        
        # Texto grande do combo count
        combo_text = f"{fighter.combo_system.combo_count} HIT COMBO!"
        text_surface = self.font_large.render(combo_text, True, (255, 100, 100))
        text_x = x - text_surface.get_width() // 2
        text_y = y - text_surface.get_height() // 2
        
        # Fundo semitransparente
        bg_rect = text_surface.get_rect(topleft=(text_x - 10, text_y - 10))
        bg_rect.inflate_ip(20, 20)
        s = pygame.Surface(bg_rect.size)
        s.set_alpha(100)
        s.fill((0, 0, 0))
        screen.blit(s, bg_rect)
        
        # Texto
        screen.blit(text_surface, (text_x, text_y))
    
    def draw_fighter_name(self, screen: pygame.Surface, fighter, is_player1: bool):
        """Desenha o nome do lutador"""
        text_surface = self.font_normal.render(fighter.name, True, self.color_text)
        x = 40 if is_player1 else self.screen_width - 240
        y = 5
        screen.blit(text_surface, (x, y))
    
    def draw_round_timer(self, screen: pygame.Surface, remaining_time: float):
        """
        Desenha o timer do round
        
        Args:
            screen: Surface para desenhar
            remaining_time: Tempo restante em segundos
        """
        minutes = int(remaining_time) // 60
        seconds = int(remaining_time) % 60
        timer_text = f"{minutes}:{seconds:02d}"
        
        text_surface = self.font_normal.render(timer_text, True, self.color_text)
        x = (self.screen_width - text_surface.get_width()) // 2
        y = 20
        screen.blit(text_surface, (x, y))
    
    def draw_state_info(self, screen: pygame.Surface, fighter, is_player1: bool):
        """Desenha informações de debug sobre o estado do lutador"""
        info_text = f"State: {fighter.current_state.name}"
        text_surface = self.font_small.render(info_text, True, (200, 200, 200))
        
        x = 30 if is_player1 else self.screen_width - 400
        y = self.screen_height - 60
        screen.blit(text_surface, (x, y))
        
        # Mostrar hitstun
        if fighter.hitstun_frames_remaining > 0:
            hitstun_text = f"Hitstun: {fighter.hitstun_frames_remaining}"
            hitstun_surface = self.font_small.render(hitstun_text, True, (255, 100, 100))
            screen.blit(hitstun_surface, (x, y + 25))
        
        # Mostrar blockstun
        if fighter.blockstun_frames_remaining > 0:
            blockstun_text = f"Blockstun: {fighter.blockstun_frames_remaining}"
            blockstun_surface = self.font_small.render(blockstun_text, True, (100, 150, 255))
            screen.blit(blockstun_surface, (x, y + 50))
    
    def draw_fatality_ready(self, screen: pygame.Surface):
        """Exibe "FINISH HIM!" quando um lutador pode executar fatality"""
        finish_him_text = "FINISH HIM!"
        text_surface = self.font_large.render(finish_him_text, True, (255, 0, 0))
        x = (self.screen_width - text_surface.get_width()) // 2
        y = self.screen_height // 2 - 100
        
        # Efeito de piscar
        screen.blit(text_surface, (x, y))
    
    def draw_fatality_executed(self, screen: pygame.Surface, fatality_name: str):
        """Exibe a mensagem de FATALITY executado"""
        fatality_text = "★ FATALITY! ★"
        text_surface = self.font_large.render(fatality_text, True, (255, 0, 0))
        x = (self.screen_width - text_surface.get_width()) // 2
        y = self.screen_height // 2 - 50
        
        screen.blit(text_surface, (x, y))
        
        # Nome do fatality
        name_surface = self.font_normal.render(fatality_name, True, (255, 100, 0))
        name_x = (self.screen_width - name_surface.get_width()) // 2
        name_y = y + 60
        screen.blit(name_surface, (name_x, name_y))
    
    def draw_all(self, screen: pygame.Surface, p1_fighter, p2_fighter, round_timer: float = 0.0):
        """
        Desenha toda a HUD com informações de ambos os lutadores
        
        Args:
            screen: Surface para desenhar
            p1_fighter: Objeto Fighter do Player 1
            p2_fighter: Objeto Fighter do Player 2
            round_timer: Tempo restante do round
        """
        # Player 1
        self.draw_fighter_name(screen, p1_fighter, True)
        self.draw_health_bar(screen, p1_fighter, True)
        self.draw_super_meter(screen, p1_fighter, True)
        self.draw_state_info(screen, p1_fighter, True)
        
        # Player 2
        self.draw_fighter_name(screen, p2_fighter, False)
        self.draw_health_bar(screen, p2_fighter, False)
        self.draw_super_meter(screen, p2_fighter, False)
        self.draw_state_info(screen, p2_fighter, False)
        
        # Round timer
        if round_timer > 0:
            self.draw_round_timer(screen, round_timer)
        
        # Combos (se houver)
        if p1_fighter.combo_system.combo_count > 0:
            self.draw_combo_counter(screen, p1_fighter, True)
        if p2_fighter.combo_system.combo_count > 0:
            self.draw_combo_counter(screen, p2_fighter, False)
