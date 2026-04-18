"""
MORTAL KOMBAT - Sistema de Input Buffer
Buffer circular de 60 frames para reconhecimento de comandos especiais
"""

from collections import deque
from dataclasses import dataclass
from typing import List
from game.enums import InputDirection, InputButton, BUFFER_SIZE, COMMAND_WINDOW

@dataclass
class InputEntry:
    """Entrada de input registrada"""
    direction: InputDirection
    button: InputButton
    frame: int

class InputBuffer:
    """Buffer circular que mantém histórico de inputs dos últimos 60 frames"""
    
    def __init__(self):
        self.buffer: deque = deque(maxlen=BUFFER_SIZE)
        self.current_frame = 0
    
    def record_input(self, direction: InputDirection, button: InputButton):
        """Registra um novo input no buffer"""
        entry = InputEntry(direction, button, self.current_frame)
        self.buffer.append(entry)
    
    def update(self):
        """Incrementa o contador de frames"""
        self.current_frame += 1
    
    def get_recent_inputs(self, window: int = COMMAND_WINDOW) -> List[InputEntry]:
        """Retorna os últimos N inputs dentro da janela de comando"""
        return list(self.buffer)[-window:] if len(self.buffer) >= 1 else []
    
    def check_command_sequence(self, command_sequence: List[tuple]) -> bool:
        """
        Verifica se uma sequência de comandos foi executada
        
        Args:
            command_sequence: [(direction1, button1, frame_window1), ...]
                Ex: [(InputDirection.DOWN, InputButton.NONE, 5), 
                     (InputDirection.FORWARD, InputButton.NONE, 10),
                     (InputDirection.NONE, InputButton.LP, 15)]
        
        Returns:
            True se a sequência foi encontrada nos últimos frames
        """
        recent = self.get_recent_inputs(COMMAND_WINDOW + 10)
        
        if not recent:
            return False
        
        sequence_index = 0
        
        for entry in recent:
            if sequence_index >= len(command_sequence):
                return True
            
            expected_dir, expected_btn, max_frame = command_sequence[sequence_index]
            
            # Verifica se o input está dentro da janela de frames
            if (expected_dir == InputDirection.NONE or entry.direction == expected_dir) and \
               (expected_btn == InputButton.NONE or entry.button == expected_btn):
                sequence_index += 1
        
        return sequence_index >= len(command_sequence)
    
    def check_fireball_command(self) -> bool:
        """↓ → LP"""
        sequence = [
            (InputDirection.DOWN, InputButton.NONE, 10),
            (InputDirection.FORWARD, InputButton.NONE, 10),
            (InputDirection.NONE, InputButton.LP, 10),
        ]
        return self.check_command_sequence(sequence)
    
    def check_spear_command(self) -> bool:
        """↓ ↑ LP"""
        sequence = [
            (InputDirection.DOWN, InputButton.NONE, 10),
            (InputDirection.UP, InputButton.NONE, 10),
            (InputDirection.NONE, InputButton.LP, 10),
        ]
        return self.check_command_sequence(sequence)
    
    def check_teleport_command(self) -> bool:
        """↓ ↓ LP"""
        sequence = [
            (InputDirection.DOWN, InputButton.NONE, 8),
            (InputDirection.DOWN, InputButton.NONE, 8),
            (InputDirection.NONE, InputButton.LP, 10),
        ]
        return self.check_command_sequence(sequence)
    
    def check_super_kick_command(self) -> bool:
        """↓ ↓ HK"""
        sequence = [
            (InputDirection.DOWN, InputButton.NONE, 8),
            (InputDirection.DOWN, InputButton.NONE, 8),
            (InputDirection.NONE, InputButton.HK, 10),
        ]
        return self.check_command_sequence(sequence)
    
    def check_throw_command(self) -> bool:
        """→ LP + MP (input simultâneo)"""
        sequence = [
            (InputDirection.FORWARD, InputButton.LP, 10),
        ]
        return self.check_command_sequence(sequence)
    
    def clear(self):
        """Limpa o buffer"""
        self.buffer.clear()
        self.current_frame = 0
