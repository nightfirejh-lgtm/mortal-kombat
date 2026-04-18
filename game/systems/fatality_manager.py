"""
MORTAL KOMBAT - Sistema de Fatalities
Gerencia a execução de movimentos finalizadores
"""

from typing import Optional
from game.enums import FighterState, FATALITY_WINDOW

class FatalityManager:
    """
    Gerencia o fluxo de execução de Fatalities
    
    [Fim da Luta] → [Trigger "FINISH HIM!"] → [Animação de Dizzy]
    ↓
    [Janela de 5 segundos para input]
    ↓
    [Validação: Input correto? Distância correta?]
    ↓ SIM / NÃO
    [Executa Fatality] / [Vitória simples]
    """
    
    def __init__(self):
        self.is_in_fatality_window = False
        self.remaining_fatality_window = 0.0
        self.loser_fighter = None
        self.winner_fighter = None
    
    def trigger_finish_him_state(self, loser, winner):
        """
        Chamado quando uma luta termina (alguém bate vida 0)
        
        Args:
            loser: Lutador que perdeu
            winner: Lutador que ganhou
        """
        self.loser_fighter = loser
        self.winner_fighter = winner
        
        # Coloca o perdedor em estado "Finish Him"
        loser.current_state = FighterState.FATALITY_INPUT
        loser.blocking = False
        loser.velocity_x = 0
        loser.velocity_y = 0
        
        # Marca como pronto para fatality
        loser.set_fatality_ready(FATALITY_WINDOW)
        
        # Inicia a janela
        self.is_in_fatality_window = True
        self.remaining_fatality_window = FATALITY_WINDOW
        
        print(f"[FATALITY MODE] {winner.name} pode executar um Fatality em {loser.name}!")
        print(f"Comando: {loser.fatalities[0].command if loser.fatalities else 'Não disponível'}")
    
    def update(self, delta_time: float):
        """Atualiza o contador da janela de fatality"""
        if self.is_in_fatality_window:
            self.remaining_fatality_window -= delta_time
            if self.remaining_fatality_window <= 0:
                self._on_fatality_window_expired()
    
    def _on_fatality_window_expired(self):
        """Chamado quando a janela de fatality expira"""
        self.is_in_fatality_window = False
        if self.loser_fighter:
            self.loser_fighter.current_state = FighterState.DEAD
        print("[FATALITY MODE] Janela expirada. Vitória normal!")
    
    def validate_and_execute_fatality(self, winner, loser, fatality_index: int = 0) -> bool:
        """
        Valida e executa um fatality se os requisitos forem atendidos
        
        Args:
            winner: Lutador que está executando o fatality
            loser: Lutador que vai receber o fatality
            fatality_index: Índice do fatality (0 ou 1 normalmente)
        
        Returns:
            True se o fatality foi executado
        """
        if not self.is_in_fatality_window:
            return False
        
        if fatality_index >= len(loser.fatalities):
            return False
        
        # Validação de distância
        distance = abs(winner.x - loser.x)
        fatality_data = loser.fatalities[fatality_index]
        
        if distance < fatality_data.min_distance or distance > fatality_data.max_distance:
            print(f"[FATALITY] Distância incorreta! {distance:.0f} (Min: {fatality_data.min_distance}, Max: {fatality_data.max_distance})")
            self._on_fatality_window_expired()
            return False
        
        # Executa a sequência de fatality
        self._execute_fatality_sequence(winner, loser, fatality_data)
        return True
    
    def _execute_fatality_sequence(self, winner, loser, fatality_data):
        """
        Executa a sequência completa de um fatality
        
        Args:
            winner: Lutador que executa
            loser: Lutador que morre
            fatality_data: Dados do fatality
        """
        print("\n" + "="*60)
        print(f"★ FATALITY! ★")
        print(f"Golpe: {fatality_data.name}")
        print(f"Descrição: {fatality_data.description}")
        print(f"Duração: {fatality_data.animation_duration}s")
        print("="*60 + "\n")
        
        # Coloca ambos em estado de fatality
        winner.current_state = FighterState.FATALITY_ANIMATION
        loser.current_state = FighterState.FATALITY_ANIMATION
        
        # Congela a posição de ambos
        winner.velocity_x = 0
        winner.velocity_y = 0
        loser.velocity_x = 0
        loser.velocity_y = 0
        
        # Finaliza a janela
        self.is_in_fatality_window = False
        
        # O jogo sera encerrado depois da animação
        # (isso seria feito com um timer nos 3.5 segundos da animação)
    
    def reset(self):
        """Reseta o gerenciador de fatality"""
        self.is_in_fatality_window = False
        self.remaining_fatality_window = 0.0
        self.loser_fighter = None
        self.winner_fighter = None

class FatalityInputValidator:
    """
    Valida se o input do jogador corresponde ao comando do fatality
    """
    
    @staticmethod
    def validate_command(input_sequence: str, required_command: str) -> bool:
        """
        Valida se a sequência de input bate com o comando
        
        Args:
            input_sequence: String com inputs executados (ex: "→ ↓ LP")
            required_command: Comando do fatality (ex: "↓ ↓ →")
        
        Returns:
            True se o comando foi executado corretamente
        """
        # Simplificado: comparação direta
        # Em um jogo real, seria mais elaborado com janelas de frames
        return input_sequence.strip() == required_command.strip()
