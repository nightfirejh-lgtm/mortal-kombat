"""
MORTAL KOMBAT - Jogo Principal
Implementação completa de um jogo de luta 2.5D estilo Mortal Kombat 9
Baseado no Prompt Extremo — Modo Lenda
"""

import pygame
import sys
import random
from typing import Optional
from game.fighters.roster import Scorpion, SubZero, Raiden, LiuKang, Kitana
from game.fighters.fighter_base import Fighter
from game.systems.combat_manager import CombatManager
from game.ui.hud import HUD
from game.enums import (
    GAME_WIDTH, GAME_HEIGHT, FPS, InputDirection, InputButton, FighterState
)

class MortalKombatGame:
    """
    Gerenciador principal do jogo
    Controla o game loop, input, render e eventos
    """
    
    FIGHTER_ROSTER = [Scorpion, SubZero, Raiden, LiuKang, Kitana]
    ROSTER_NAMES = ["Scorpion", "Sub-Zero", "Raiden", "Liu Kang", "Kitana"]
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
        pygame.display.set_caption("MORTAL KOMBAT - Protótipo de Luta")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_state = "SELECT"  # SELECT, FIGHT, FATALITY, RESULTS
        
        # HUD
        self.hud = HUD(GAME_WIDTH, GAME_HEIGHT)
        
        # Lutadores
        self.p1: Optional[Fighter] = None
        self.p2: Optional[Fighter] = None
        self.combat_manager: Optional[CombatManager] = None
        
        # Seleção de personagem
        self.p1_selected_index = 0
        self.p2_selected_index = 1
        self.selection_confirmed_p1 = False
        self.selection_confirmed_p2 = False
        
        # Fatality input
        self.fatality_input_p1 = ""
        self.fatality_input_p2 = ""
        
        print("="*60)
        print("★ MORTAL KOMBAT - PROTÓTIPO DE LUTA ★")
        print("Baseado no Prompt Extremo — Modo Lenda")
        print("="*60)
        print("\nPersonagens disponíveis:")
        for i, name in enumerate(self.ROSTER_NAMES):
            print(f"  {i+1}. {name}")
        print("\nControles:")
        print("  P1 (Esquerda): Arrow Keys para movimento, ASDF para ataques")
        print("  P2 (Direita): IJKL para movimento, UIOM para ataques")
        print("  SPACE para especial, R para reset\n")
    
    def handle_events(self):
        """Processa eventos de input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if self.game_state == "SELECT":
                    self._handle_select_input(event)
                elif self.game_state == "FIGHT":
                    self._handle_fight_input(event)
                elif self.game_state == "FATALITY":
                    self._handle_fatality_input(event)
    
    def _handle_select_input(self, event: pygame.event.Event):
        """Processa input durante seleção de personagem"""
        if not self.selection_confirmed_p1:
            if event.key == pygame.K_LEFT:
                self.p1_selected_index = (self.p1_selected_index - 1) % len(self.FIGHTER_ROSTER)
            elif event.key == pygame.K_RIGHT:
                self.p1_selected_index = (self.p1_selected_index + 1) % len(self.FIGHTER_ROSTER)
            elif event.key == pygame.K_RETURN:
                self.selection_confirmed_p1 = True
                print(f"Player 1 selecionou: {self.ROSTER_NAMES[self.p1_selected_index]}")
        
        if not self.selection_confirmed_p2:
            if event.key == pygame.K_j:
                self.p2_selected_index = (self.p2_selected_index - 1) % len(self.FIGHTER_ROSTER)
            elif event.key == pygame.K_l:
                self.p2_selected_index = (self.p2_selected_index + 1) % len(self.FIGHTER_ROSTER)
            elif event.key == pygame.K_i:
                self.selection_confirmed_p2 = True
                print(f"Player 2 selecionou: {self.ROSTER_NAMES[self.p2_selected_index]}")
        
        # Se ambos confirmaram, inicia a luta
        if self.selection_confirmed_p1 and self.selection_confirmed_p2:
            self._start_fight()
    
    def _handle_fight_input(self, event: pygame.event.Event):
        """Processa input durante a luta"""
        key = event.key
        
        # Reset
        if key == pygame.K_r:
            self.game_state = "SELECT"
            self.selection_confirmed_p1 = False
            self.selection_confirmed_p2 = False
            self.p1_selected_index = 0
            self.p2_selected_index = 1
            return
        
        # Player 1 (Arrows)
        if key == pygame.K_LEFT:
            self.p1.input_buffer.record_input(InputDirection.BACKWARD, InputButton.NONE)
            self.p1.move(InputDirection.BACKWARD)
        elif key == pygame.K_RIGHT:
            self.p1.input_buffer.record_input(InputDirection.FORWARD, InputButton.NONE)
            self.p1.move(InputDirection.FORWARD)
        elif key == pygame.K_UP:
            self.p1.input_buffer.record_input(InputDirection.UP, InputButton.NONE)
            self.p1.jump()
        elif key == pygame.K_DOWN:
            self.p1.input_buffer.record_input(InputDirection.DOWN, InputButton.NONE)
            self.p1.crouch()
        
        # Player 1 Ataques (ASDF)
        elif key == pygame.K_a:
            self.p1.input_buffer.record_input(InputDirection.NONE, InputButton.LP)
            print(f"{self.p1.name} executa Light Punch!")
        elif key == pygame.K_s:
            self.p1.input_buffer.record_input(InputDirection.NONE, InputButton.MP)
            print(f"{self.p1.name} executa Medium Punch!")
        elif key == pygame.K_d:
            self.p1.input_buffer.record_input(InputDirection.NONE, InputButton.HP)
            print(f"{self.p1.name} executa Heavy Punch!")
        elif key == pygame.K_f:
            self.p1.input_buffer.record_input(InputDirection.NONE, InputButton.BLOCK)
            self.p1.block()
        
        # Player 2 (IJKL)
        elif key == pygame.K_j:
            self.p2.input_buffer.record_input(InputDirection.BACKWARD, InputButton.NONE)
            self.p2.move(InputDirection.BACKWARD)
        elif key == pygame.K_l:
            self.p2.input_buffer.record_input(InputDirection.FORWARD, InputButton.NONE)
            self.p2.move(InputDirection.FORWARD)
        elif key == pygame.K_i:
            self.p2.input_buffer.record_input(InputDirection.UP, InputButton.NONE)
            self.p2.jump()
        elif key == pygame.K_k:
            self.p2.input_buffer.record_input(InputDirection.DOWN, InputButton.NONE)
            self.p2.crouch()
        
        # Player 2 Ataques (UIOM)
        elif key == pygame.K_u:
            self.p2.input_buffer.record_input(InputDirection.NONE, InputButton.LP)
            print(f"{self.p2.name} executa Light Punch!")
        elif key == pygame.K_i:
            self.p2.input_buffer.record_input(InputDirection.NONE, InputButton.MP)
            print(f"{self.p2.name} executa Medium Punch!")
        elif key == pygame.K_o:
            self.p2.input_buffer.record_input(InputDirection.NONE, InputButton.HP)
            print(f"{self.p2.name} executa Heavy Punch!")
        elif key == pygame.K_m:
            self.p2.input_buffer.record_input(InputDirection.NONE, InputButton.BLOCK)
            self.p2.block()
        
        # Special moves (SPACE para ambos)
        elif key == pygame.K_SPACE:
            # Tenta executar X-Ray do player 1
            if self.p1.execute_xray():
                print(f"★ {self.p1.name} executa X-RAY ATTACK! ★")
    
    def _handle_fatality_input(self, event: pygame.event.Event):
        """Processa input durante execução de fatality"""
        key = event.key
        
        # Mapear teclas para comandos de fatality
        commands_p1 = {
            pygame.K_LEFT: "←",
            pygame.K_RIGHT: "→",
            pygame.K_UP: "↑",
            pygame.K_DOWN: "↓",
            pygame.K_a: "LP",
            pygame.K_s: "MP",
            pygame.K_d: "HP",
        }
        
        commands_p2 = {
            pygame.K_j: "←",
            pygame.K_l: "→",
            pygame.K_i: "↑",
            pygame.K_k: "↓",
            pygame.K_u: "LP",
            pygame.K_i: "MP",
            pygame.K_o: "HP",
        }
        
        if key in commands_p1:
            self.fatality_input_p1 += commands_p1[key] + " "
        if key in commands_p2:
            self.fatality_input_p2 += commands_p2[key] + " "
    
    def _start_fight(self):
        """Inicia uma nova luta com os personagens selecionados"""
        # Criar instâncias dos lutadores
        fighter_class_p1 = self.FIGHTER_ROSTER[self.p1_selected_index]
        fighter_class_p2 = self.FIGHTER_ROSTER[self.p2_selected_index]
        
        self.p1 = fighter_class_p1(GAME_WIDTH // 4, GAME_HEIGHT - 120, is_player1=True)
        self.p2 = fighter_class_p2((GAME_WIDTH * 3) // 4, GAME_HEIGHT - 120, is_player1=False)
        
        self.p1.ground_position_y = self.p1.y
        self.p2.ground_position_y = self.p2.y
        
        self.combat_manager = CombatManager()
        self.game_state = "FIGHT"
        
        print(f"\n{'='*60}")
        print(f"→ LUTA: {self.p1.name} vs {self.p2.name}")
        print(f"{'='*60}\n")
    
    def update(self):
        """Atualiza a lógica do jogo"""
        if self.game_state == "FIGHT":
            delta_time = self.clock.tick(FPS) / 1000.0  # Converter para segundos
            
            # Atualizar o combate
            self.combat_manager.update(self.p1, self.p2, delta_time)
            
            # Verificar se deve mudar para fatality
            if self.combat_manager.fatality_manager.is_in_fatality_window:
                self.game_state = "FATALITY"
        
        elif self.game_state == "FATALITY":
            delta_time = self.clock.tick(FPS) / 1000.0
            self.combat_manager.update(self.p1, self.p2, delta_time)
            
            # Aguardar input ou timeout
            if not self.combat_manager.fatality_manager.is_in_fatality_window:
                self.game_state = "RESULTS"
        
        else:
            self.clock.tick(FPS)
    
    def draw(self):
        """Renderiza o jogo na tela"""
        # Fundo
        self.screen.fill((20, 20, 30))
        
        # Cenário (simplificado)
        pygame.draw.line(self.screen, (100, 100, 100), 
                        (0, GAME_HEIGHT - 100), 
                        (GAME_WIDTH, GAME_HEIGHT - 100), 5)
        
        if self.game_state == "SELECT":
            self._draw_select_screen()
        
        elif self.game_state in ["FIGHT", "FATALITY"]:
            # Desenhar lutadores
            self.p1.draw(self.screen)
            self.p2.draw(self.screen)
            
            # Desenhar HUD
            self.hud.draw_all(self.screen, self.p1, self.p2, self.combat_manager.round_time)
            
            # Se está em fatality
            if self.combat_manager.fatality_manager.is_in_fatality_window:
                self.hud.draw_fatality_ready(self.screen)
            
            # Debug info
            self._draw_debug_info()
        
        elif self.game_state == "RESULTS":
            self._draw_results_screen()
        
        pygame.display.flip()
    
    def _draw_select_screen(self):
        """Desenha a tela de seleção de personagem"""
        font_large = pygame.font.Font(None, 64)
        font_medium = pygame.font.Font(None, 48)
        font_small = pygame.font.Font(None, 32)
        
        # Título
        title = font_large.render("MORTAL KOMBAT", True, (255, 0, 0))
        self.screen.blit(title, (GAME_WIDTH // 2 - title.get_width() // 2, 30))
        
        subtitle = font_medium.render("Selecione seus Personagens", True, (255, 255, 255))
        self.screen.blit(subtitle, (GAME_WIDTH // 2 - subtitle.get_width() // 2, 120))
        
        # Player 1
        p1_text = font_medium.render("PLAYER 1", True, (100, 100, 255))
        self.screen.blit(p1_text, (50, 200))
        
        p1_fighter = self.ROSTER_NAMES[self.p1_selected_index]
        p1_fighter_text = font_medium.render(p1_fighter, True, 
                                            (255, 100, 100) if not self.selection_confirmed_p1 else (100, 255, 100))
        self.screen.blit(p1_fighter_text, (50, 280))
        
        if not self.selection_confirmed_p1:
            p1_controls = font_small.render("← → para selecionar | ENTER para confirmar", True, (200, 200, 200))
            self.screen.blit(p1_controls, (50, 340))
        else:
            p1_confirmed = font_small.render("✓ Confirmado", True, (100, 255, 100))
            self.screen.blit(p1_confirmed, (50, 340))
        
        # Player 2
        p2_text = font_medium.render("PLAYER 2", True, (255, 100, 100))
        self.screen.blit(p2_text, (GAME_WIDTH - 300, 200))
        
        p2_fighter = self.ROSTER_NAMES[self.p2_selected_index]
        p2_fighter_text = font_medium.render(p2_fighter, True,
                                            (255, 100, 100) if not self.selection_confirmed_p2 else (100, 255, 100))
        self.screen.blit(p2_fighter_text, (GAME_WIDTH - 300, 280))
        
        if not self.selection_confirmed_p2:
            p2_controls = font_small.render("J L para selecionar | I para confirmar", True, (200, 200, 200))
            self.screen.blit(p2_controls, (GAME_WIDTH - 450, 340))
        else:
            p2_confirmed = font_small.render("✓ Confirmado", True, (100, 255, 100))
            self.screen.blit(p2_confirmed, (GAME_WIDTH - 300, 340))
    
    def _draw_results_screen(self):
        """Desenha a tela de resultados"""
        font_large = pygame.font.Font(None, 64)
        font_medium = pygame.font.Font(None, 48)
        font_small = pygame.font.Font(None, 32)
        
        # Determinar vencedor
        if self.p1.current_health > 0 and self.p2.current_health <= 0:
            winner_text = font_large.render(f"★ {self.p1.name} VENCE! ★", True, (100, 255, 100))
        elif self.p2.current_health > 0 and self.p1.current_health <= 0:
            winner_text = font_large.render(f"★ {self.p2.name} VENCE! ★", True, (100, 255, 100))
        else:
            winner_text = font_large.render("★ EMPATE! ★", True, (255, 255, 100))
        
        self.screen.blit(winner_text, (GAME_WIDTH // 2 - winner_text.get_width() // 2, GAME_HEIGHT // 2 - 100))
        
        # Instrução
        restart_text = font_small.render("Pressione R para voltar ao menu", True, (200, 200, 200))
        self.screen.blit(restart_text, (GAME_WIDTH // 2 - restart_text.get_width() // 2, GAME_HEIGHT // 2 + 100))
    
    def _draw_debug_info(self):
        """Desenha informações de debug (opcional)"""
        font = pygame.font.Font(None, 20)
        
        fps_text = font.render(f"FPS: {int(self.clock.get_fps())}", True, (200, 200, 200))
        self.screen.blit(fps_text, (GAME_WIDTH - 150, 10))
        
        # Estados dos lutadores
        p1_state = font.render(f"P1: {self.p1.current_state.name}", True, (100, 100, 255))
        p2_state = font.render(f"P2: {self.p2.current_state.name}", True, (255, 100, 100))
        self.screen.blit(p1_state, (GAME_WIDTH - 250, 35))
        self.screen.blit(p2_state, (GAME_WIDTH - 250, 60))
    
    def run(self):
        """Loop principal do jogo"""
        print("Jogo iniciado! Selecione os personagens para começar...\n")
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
        
        pygame.quit()
        sys.exit()

def main():
    """Função principal"""
    game = MortalKombatGame()
    game.run()

if __name__ == "__main__":
    main()
