"""
MORTAL KOMBAT - Classe Base do Lutador (Fighter)
Implementa a máquina de estados finitos, animações básicas e mecânicas core
"""

import random
from dataclasses import dataclass
from typing import Optional, List, Tuple
import pygame
from game.enums import (
    FighterState, InputDirection, InputButton, SpecialMove,
    MAX_HEALTH, MAX_SUPER_METER, METER_GAIN_ON_HIT, METER_GAIN_ON_BLOCK,
    XRAY_COST, XRAY_ARMOR_FRAMES, XRAY_DAMAGE_PERCENT,
    GAME_WIDTH, GAME_HEIGHT
)
from game.systems.input_buffer import InputBuffer
from game.systems.combat import ComboSystem, AttackData, DamageCalculator

@dataclass
class FatalityData:
    """Dados de um fatality"""
    name: str
    command: str  # String descritiva do comando
    min_distance: float
    max_distance: float
    animation_duration: float
    description: str

class Fighter:
    """
    Classe base para todos os lutadores
    Implementa: Estado, Input, Super Meter, Combos, Fatalities
    """
    
    def __init__(self, name: str, x: float, y: float, is_player1: bool = True):
        # Identidade
        self.name = name
        self.is_player1 = is_player1
        self.x = x
        self.y = y
        self.facing_right = is_player1  # True = direita, False = esquerda
        
        # Stats básicos
        self.max_health = MAX_HEALTH
        self.current_health = MAX_HEALTH
        self.walk_speed = 3.5
        self.dash_speed = 8.0
        self.damage_multiplier = 1.0
        self.air_control = 0.7
        
        # Super Meter (0 a 3 barras)
        self.super_meter = 0.0
        self.max_super_meter = MAX_SUPER_METER
        
        # Estado de luta
        self.current_state = FighterState.IDLE
        self.previous_state = FighterState.IDLE
        
        # Timers de frame
        self.hitstun_frames_remaining = 0
        self.blockstun_frames_remaining = 0
        self.frame_counter = 0
        self.action_recovery_frames = 0
        
        # Armor
        self.has_armor = False
        self.armor_frames_remaining = 0
        
        # Input
        self.input_buffer = InputBuffer()
        self.blocking = False
        self.is_crouching = False
        self.is_jumping = False
        self.jump_velocity_y = 0.0
        
        # Combat
        self.combo_system = ComboSystem()
        self.damage_calculator = DamageCalculator()
        self.last_attack_data: Optional[AttackData] = None
        
        # Fatality
        self.fatalities: List[FatalityData] = self._initialize_fatalities()
        self.fatality_ready = False
        self.fatality_input_window = 0.0
        
        # Movimento
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.acceleration_y = 0.5  # Gravidade
        self.ground_position_y = y
        
        # Visual
        self.width = 60
        self.height = 120
        self.color = (100, 100, 255) if is_player1 else (255, 100, 100)
        
    def update(self, delta_time: float):
        """Atualiza o estado do lutador a cada frame"""
        self.frame_counter += 1
        self.input_buffer.update()
        self.combo_system.update()
        
        # Atualizar timers
        if self.hitstun_frames_remaining > 0:
            self.hitstun_frames_remaining -= 1
        if self.blockstun_frames_remaining > 0:
            self.blockstun_frames_remaining -= 1
        if self.armor_frames_remaining > 0:
            self.armor_frames_remaining -= 1
        if self.action_recovery_frames > 0:
            self.action_recovery_frames -= 1
        
        # Atualizar armor
        self.has_armor = self.armor_frames_remaining > 0
        
        # Máquina de estados
        self._update_state_machine()
        
        # Atualizar posição com gravidade
        self._update_physics()
        
        # Limitar posição na tela
        self._clamp_position()
    
    def _update_state_machine(self):
        """Executa a lógica da máquina de estados"""
        
        if self.current_state == FighterState.DEAD:
            return
        
        # Se está em hitstun
        if self.hitstun_frames_remaining > 0:
            self.current_state = FighterState.HITSTUN
            return
        
        # Se está em blockstun
        if self.blockstun_frames_remaining > 0:
            self.current_state = FighterState.BLOCKSTUN
            self.blocking = True
            return
        
        # Se está no ar
        if self.is_jumping:
            self.current_state = FighterState.JUMPING
            return
        
        # Se está pulando
        if self.velocity_y != 0:
            self.current_state = FighterState.JUMPING
            return
        
        # Estado idle padrão
        if self.current_state not in [FighterState.ATTACKING, FighterState.SPECIAL_ATTACK,
                                       FighterState.ENHANCED_ATTACK, FighterState.XRAY_ATTACK,
                                       FighterState.FATALITY_ANIMATION]:
            
            if self.is_crouching:
                self.current_state = FighterState.CROUCHING
            elif self.velocity_x != 0:
                self.current_state = FighterState.WALKING_FORWARD if self.velocity_x > 0 else FighterState.WALKING_BACKWARD
            else:
                self.current_state = FighterState.IDLE
    
    def _update_physics(self):
        """Atualiza posição com gravidade"""
        # Gravidade
        self.velocity_y += self.acceleration_y
        
        # Velocidade máxima cai
        if self.velocity_y > 10:
            self.velocity_y = 10
        
        # Atualizar Y
        self.y += self.velocity_y
        
        # Detecção de chão
        if self.y >= self.ground_position_y:
            self.y = self.ground_position_y
            self.velocity_y = 0
            self.is_jumping = False
        
        # Atualizar X
        self.x += self.velocity_x
    
    def _clamp_position(self):
        """Limita a posição do lutador na tela"""
        margin = self.width // 2
        
        if self.x < margin:
            self.x = margin
        if self.x > GAME_WIDTH - margin:
            self.x = GAME_WIDTH - margin
    
    def move(self, direction: InputDirection):
        """Executa movimento horizontal"""
        if direction == InputDirection.FORWARD:
            self.velocity_x = self.walk_speed if self.facing_right else -self.walk_speed
        elif direction == InputDirection.BACKWARD:
            self.velocity_x = -self.walk_speed if self.facing_right else self.walk_speed
        else:
            self.velocity_x = 0
    
    def jump(self):
        """Executa pulo"""
        if self.velocity_y == 0:  # Só pode pular no chão
            self.velocity_y = -8.0
            self.is_jumping = True
    
    def crouch(self):
        """Entra em estado de agachamento"""
        self.is_crouching = True
        self.velocity_x = 0
    
    def stand(self):
        """Sai do agachamento"""
        self.is_crouching = False
    
    def block(self):
        """Ativa bloqueio"""
        self.blocking = True
    
    def unblock(self):
        """Desativa bloqueio"""
        self.blocking = False
    
    def apply_damage(self, raw_damage: float, is_blocked: bool = False, is_crushing_counter: bool = False):
        """
        Aplica dano ao lutador
        
        Args:
            raw_damage: Dano bruto antes do scaling
            is_blocked: Se foi bloqueado
            is_crushing_counter: Se foi counter hit
        """
        # Se tem armor, nega o dano
        if self.has_armor:
            self.has_armor = False
            return
        
        final_damage = self.damage_calculator.calculate_total_damage(
            raw_damage,
            self.damage_multiplier,
            is_blocked
        )
        
        self.current_health = max(0, self.current_health - final_damage)
        
        if self.current_health <= 0:
            self.current_state = FighterState.DEAD
            self.current_health = 0
        
        # Ganho de super meter no ataque que recebeu dano
        if is_blocked:
            self.super_meter = min(self.max_super_meter, self.super_meter + METER_GAIN_ON_BLOCK)
        
        # Atualizar combo
        if not is_blocked:
            self.combo_system.on_hit()
    
    def receive_hitstun(self, hitstun_frames: int):
        """Coloca o lutador em hitstun"""
        self.hitstun_frames_remaining = hitstun_frames
        self.blocking = False
        self.combo_system.on_hit()
    
    def receive_blockstun(self, blockstun_frames: int):
        """Coloca o lutador em blockstun"""
        self.blockstun_frames_remaining = blockstun_frames
    
    def gain_super_meter(self, amount: float):
        """Adiciona super meter"""
        self.super_meter = min(self.max_super_meter, self.super_meter + amount)
    
    def execute_xray(self):
        """Executa X-Ray Attack (3 barras de super meter)"""
        if self.super_meter < XRAY_COST:
            return False
        
        if not self.can_act():
            return False
        
        # Consome as barras
        self.super_meter = 0.0
        
        # Ativa armor
        self.has_armor = True
        self.armor_frames_remaining = XRAY_ARMOR_FRAMES
        
        # Transiciona para o estado de X-Ray
        self.current_state = FighterState.XRAY_ATTACK
        self.action_recovery_frames = 120  # 2 segundos
        
        return True
    
    def execute_special_move(self, special_move: SpecialMove, is_enhanced: bool = False) -> bool:
        """
        Executa um movimento especial
        
        Args:
            special_move: Qual movimento especial
            is_enhanced: Se é versão EX (custa 1 barra)
        
        Returns:
            True se foi executado
        """
        if not self.can_act():
            return False
        
        # Verifica super meter
        if is_enhanced and self.super_meter < 1.0:
            return False
        
        if is_enhanced:
            self.super_meter -= 1.0
            damage_bonus = 1.25
        else:
            damage_bonus = 1.0
        
        # Transiciona para estado especial
        state = FighterState.ENHANCED_ATTACK if is_enhanced else FighterState.SPECIAL_ATTACK
        self.current_state = state
        self.action_recovery_frames = 45  # ~0.75 segundos
        
        return True
    
    def can_act(self) -> bool:
        """Retorna True se o lutador pode executar uma ação (ataque, movimento especial, etc)"""
        return (self.current_state in [FighterState.IDLE, FighterState.WALKING_FORWARD, 
                                       FighterState.WALKING_BACKWARD, FighterState.CROUCHING] and
                self.hitstun_frames_remaining == 0 and
                self.blockstun_frames_remaining == 0 and
                self.action_recovery_frames == 0)
    
    def _initialize_fatalities(self) -> List[FatalityData]:
        """Inicializa Fatalities do lutador (será overridado em subclasses)"""
        return []
    
    def set_fatality_ready(self, window: float):
        """Marca que o lutador está pronto para executar um fatality"""
        self.fatality_ready = True
        self.fatality_input_window = window
    
    def trigger_fatality(self, fatality_index: int = 0) -> bool:
        """Tenta executar um fatality"""
        if not self.fatality_ready or fatality_index >= len(self.fatalities):
            return False
        
        self.current_state = FighterState.FATALITY_ANIMATION
        return True
    
    def reset(self):
        """Reseta o lutador para o estado inicial"""
        self.current_health = self.max_health
        self.super_meter = 0.0
        self.current_state = FighterState.IDLE
        self.blocking = False
        self.is_crouching = False
        self.is_jumping = False
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.hitstun_frames_remaining = 0
        self.blockstun_frames_remaining = 0
        self.action_recovery_frames = 0
        self.has_armor = False
        self.armor_frames_remaining = 0
        self.combo_system.reset_combo()
        self.input_buffer.clear()
        self.fatality_ready = False
    
    def get_hitbox(self) -> pygame.Rect:
        """Retorna a hitbox do lutador"""
        return pygame.Rect(self.x - self.width // 2, self.y - self.height,
                          self.width, self.height)
    
    def get_hurtbox(self) -> pygame.Rect:
        """Retorna a hurtbox do lutador"""
        # Hurtbox é um pouco menor que a sprite
        return pygame.Rect(self.x - self.width // 3, self.y - self.height * 0.9,
                          self.width * 0.66, self.height * 0.85)
    
    def draw(self, screen: pygame.Surface):
        """Desenha o lutador na tela"""
        # Corpo
        pygame.draw.rect(screen, self.color, self.get_hitbox())
        
        # Nome
        font = pygame.font.Font(None, 24)
        text = font.render(self.name, True, (255, 255, 255))
        screen.blit(text, (self.x - 30, self.y - self.height - 30))
    
    def __repr__(self) -> str:
        return f"{self.name} (HP: {self.current_health}/{self.max_health}, Super: {self.super_meter:.1f})"
