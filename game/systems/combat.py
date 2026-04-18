"""
MORTAL KOMBAT - Sistema de Combos e Dano
Escalamento de dano, frame advantage e lógica de combo
"""

from dataclasses import dataclass
from typing import Dict
from game.enums import DAMAGE_SCALING, MIN_DAMAGE_SCALING

@dataclass
class AttackData:
    """Dados de um ataque"""
    name: str
    base_damage: float
    startup_frames: int
    active_frames: int
    recovery_frames: int
    blockstun_frames: int
    hitstun_frames: int
    is_projectile: bool = False
    can_be_combo_starter: bool = True

class ComboSystem:
    """Sistema que gerencia combos e escalamento de dano"""
    
    def __init__(self):
        self.combo_count = 0
        self.last_hit_frame = 0
        self.combo_active = False
        self.combo_timeout = 120  # 2 segundos a 60 FPS
        self.current_frame = 0
    
    def reset_combo(self):
        """Reseta o contador de combo"""
        self.combo_count = 0
        self.combo_active = False
        self.last_hit_frame = 0
    
    def on_hit(self):
        """Chamado quando um ataque acerta"""
        self.combo_count += 1
        self.last_hit_frame = self.current_frame
        self.combo_active = True
    
    def update(self):
        """Atualiza o estado do sistema"""
        self.current_frame += 1
        
        # Timeout de combo
        if self.combo_active and (self.current_frame - self.last_hit_frame) > self.combo_timeout:
            self.reset_combo()
    
    def get_damage_scaling(self) -> float:
        """Retorna o multiplicador de dano baseado no número de hits"""
        if self.combo_count == 0:
            return 1.0
        
        scaling_index = min(self.combo_count - 1, len(DAMAGE_SCALING) - 1)
        return max(DAMAGE_SCALING[scaling_index], MIN_DAMAGE_SCALING)
    
    def calculate_scaled_damage(self, base_damage: float, damage_multiplier: float = 1.0) -> float:
        """
        Calcula o dano escalado de um ataque
        
        Fórmula: Dano Final = Dano Base × DamageScaling × DamageMultiplier
        """
        scaling = self.get_damage_scaling()
        return base_damage * scaling * damage_multiplier
    
    def get_combo_count(self) -> int:
        """Retorna o número de hits no combo atual"""
        return self.combo_count

class FrameData:
    """Gerenciador de frame data"""
    
    # Frame advantage = Blockstun causes - Attacker recovery
    
    @staticmethod
    def calculate_frame_advantage(attack_data: AttackData) -> int:
        """Calcula a vantagem de frames ao acertar bloquear"""
        blockstun = attack_data.blockstun_frames
        recovery = attack_data.recovery_frames
        return blockstun - recovery
    
    @staticmethod
    def get_startup_lag(attack_data: AttackData) -> int:
        """Retorna quantos frames leva para o ataque começar"""
        return attack_data.startup_frames
    
    @staticmethod
    def get_total_frames(attack_data: AttackData) -> int:
        """Retorna o total de frames do ataque"""
        return attack_data.startup_frames + attack_data.active_frames + attack_data.recovery_frames

class HitboxSystem:
    """Sistema de colisão entre hitbox e hurtbox"""
    
    def __init__(self):
        self.hitboxes = {}
        self.hurtboxes = {}
    
    def register_hitbox(self, fighter_id: str, hitbox_rect):
        """Registra uma hitbox para um lutador"""
        self.hitboxes[fighter_id] = hitbox_rect
    
    def register_hurtbox(self, fighter_id: str, hurtbox_rect):
        """Registra uma hurtbox para um lutador"""
        self.hurtboxes[fighter_id] = hurtbox_rect
    
    def check_collision(self, attacker_id: str, defender_id: str) -> bool:
        """Verifica se a hitbox do atacante colidiu com a hurtbox do defensor"""
        if attacker_id not in self.hitboxes or defender_id not in self.hurtboxes:
            return False
        
        hitbox = self.hitboxes[attacker_id]
        hurtbox = self.hurtboxes[defender_id]
        
        return hitbox.colliderect(hurtbox) if hitbox and hurtbox else False

class DamageCalculator:
    """Calcula dano com todos os modificadores"""
    
    def __init__(self):
        self.combo_system = ComboSystem()
    
    def calculate_total_damage(
        self,
        base_damage: float,
        damage_multiplier: float = 1.0,
        is_blocked: bool = False,
        applied_armor: bool = False
    ) -> float:
        """
        Calcula o dano total aplicado
        
        Args:
            base_damage: Dano base do ataque
            damage_multiplier: Multiplicador do personagem
            is_blocked: Se o ataque foi bloqueado
            applied_armor: Se o defensor tinha armor
        
        Returns:
            Dano final a ser aplicado
        """
        if applied_armor:
            return 0.0  # Armor anula o dano
        
        if is_blocked:
            # Dano de chip (20% do dano original)
            return base_damage * 0.2
        
        # Dano normal com scaling de combo
        scaled_damage = self.combo_system.calculate_scaled_damage(base_damage, damage_multiplier)
        return scaled_damage
