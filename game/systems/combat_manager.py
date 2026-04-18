"""
MORTAL KOMBAT - Gerenciador de Combate
Controla a lógica de colisão, dano e interação entre lutadores
"""

import math
from typing import Tuple, Optional
from game.fighters.fighter_base import Fighter
from game.systems.fatality_manager import FatalityManager
from game.systems.combat import HitboxSystem, AttackData
from game.enums import GAME_WIDTH, GAME_HEIGHT

class CombatManager:
    """
    Gerencia todo o sistema de combate entre dois lutadores
    - Detecção de colisão
    - Aplicação de dano
    - Super meter gains
    - Fluxo de fatalities
    """
    
    def __init__(self):
        self.hitbox_system = HitboxSystem()
        self.fatality_manager = FatalityManager()
        self.round_time = 99.0  # segundos
        self.max_round_time = 99.0
        self.round_active = True
        
        # Ataques comuns definidos
        self.common_attacks = {
            'light_punch': AttackData(
                name="Light Punch",
                base_damage=20,
                startup_frames=4,
                active_frames=3,
                recovery_frames=6,
                blockstun_frames=8,
                hitstun_frames=8,
                can_be_combo_starter=True
            ),
            'medium_punch': AttackData(
                name="Medium Punch",
                base_damage=45,
                startup_frames=6,
                active_frames=4,
                recovery_frames=8,
                blockstun_frames=10,
                hitstun_frames=12,
                can_be_combo_starter=True
            ),
            'heavy_punch': AttackData(
                name="Heavy Punch",
                base_damage=70,
                startup_frames=8,
                active_frames=5,
                recovery_frames=12,
                blockstun_frames=12,
                hitstun_frames=16,
                can_be_combo_starter=True
            ),
            'light_kick': AttackData(
                name="Light Kick",
                base_damage=25,
                startup_frames=5,
                active_frames=4,
                recovery_frames=7,
                blockstun_frames=9,
                hitstun_frames=9,
                can_be_combo_starter=True
            ),
            'medium_kick': AttackData(
                name="Medium Kick",
                base_damage=55,
                startup_frames=7,
                active_frames=5,
                recovery_frames=10,
                blockstun_frames=11,
                hitstun_frames=13,
                can_be_combo_starter=True
            ),
            'heavy_kick': AttackData(
                name="Heavy Kick",
                base_damage=85,
                startup_frames=10,
                active_frames=6,
                recovery_frames=14,
                blockstun_frames=14,
                hitstun_frames=18,
                can_be_combo_starter=True
            ),
        }
    
    def update(self, p1: Fighter, p2: Fighter, delta_time: float):
        """
        Atualiza o estado do combate
        
        Args:
            p1: Fighter player 1
            p2: Fighter player 2
            delta_time: Tempo em segundos desde o último frame
        """
        # Atualizar cada lutador
        p1.update(delta_time)
        p2.update(delta_time)
        
        # Atualizar timer do round
        if self.round_active:
            self.round_time -= delta_time
            if self.round_time <= 0:
                self.round_time = 0
                self._on_round_timeout(p1, p2)
        
        # Atualizar fatality manager
        self.fatality_manager.update(delta_time)
        
        # Detectar colisões e aplicar dano
        self._check_attack_collisions(p1, p2)
        
        # Verificar condições de vitória
        self._check_victory_conditions(p1, p2)
        
        # Face fighters para um ao outro
        self._update_facing(p1, p2)
    
    def _check_attack_collisions(self, p1: Fighter, p2: Fighter):
        """Detecta colisões de ataques entre os dois lutadores"""
        # Simplificado: se ambos estão atacando ao mesmo tempo, é um empate de ataques
        # Em um jogo real, haveria hitboxes precisas por frame
        
        # Simular colisão baseada em distância
        distance = abs(p1.x - p2.x)
        
        if distance < 80:  # Proximidade para ataque acertar
            # Se player 1 está atacando e player 2 não está em hitstun
            if p1.current_state.name.startswith(('ATTACKING', 'SPECIAL', 'ENHANCED', 'XRAY')) and \
               p2.hitstun_frames_remaining == 0:
                self._apply_attack(p1, p2)
            
            # Se player 2 está atacando e player 1 não está em hitstun
            elif p2.current_state.name.startswith(('ATTACKING', 'SPECIAL', 'ENHANCED', 'XRAY')) and \
                 p1.hitstun_frames_remaining == 0:
                self._apply_attack(p2, p1)
    
    def _apply_attack(self, attacker: Fighter, defender: Fighter):
        """Aplica dano de um ataque"""
        # Determinar qual tipo de ataque (aleatório para demo)
        import random
        attack_type = random.choice(['light_punch', 'medium_kick', 'heavy_punch'])
        attack_data = self.common_attacks[attack_type]
        
        is_blocked = defender.blocking
        
        if is_blocked:
            # Aplicar blockstun
            defender.receive_blockstun(attack_data.blockstun_frames)
            # Ganhar super meter ao bloquear
            defender.gain_super_meter(0.07)
            attacker.gain_super_meter(0.05)
        else:
            # Aplicar hitstun
            defender.receive_hitstun(attack_data.hitstun_frames)
        
        # Aplicar dano
        final_damage = attack_data.base_damage
        if not is_blocked:
            # Aplicar scaling de combo
            scaling = defender.combo_system.get_damage_scaling()
            final_damage = attack_data.base_damage * scaling
        
        defender.apply_damage(final_damage, is_blocked)
        attacker.gain_super_meter(0.15)  # Ganho ao acertar
        
        print(f"[HIT] {attacker.name} acertou {attack_data.name} em {defender.name}! "
              f"Dano: {final_damage:.0f} (Bloqueado: {is_blocked})")
    
    def _update_facing(self, p1: Fighter, p2: Fighter):
        """Atualiza para qual lado cada lutador está virado"""
        # Player 1 virado para a direita se está à esquerda
        p1.facing_right = p1.x < p2.x
        # Player 2 virado para a esquerda se está à direita
        p2.facing_right = p2.x < p1.x
    
    def _check_victory_conditions(self, p1: Fighter, p2: Fighter):
        """Verifica se um lutador ganhou a luta"""
        # Se player 1 ficou sem vida
        if p1.current_health <= 0 and not self.fatality_manager.is_in_fatality_window:
            self._declare_winner(p2, p1)
        
        # Se player 2 ficou sem vida
        elif p2.current_health <= 0 and not self.fatality_manager.is_in_fatality_window:
            self._declare_winner(p1, p2)
    
    def _declare_winner(self, winner: Fighter, loser: Fighter):
        """Declara o vencedor e inicia a fase de fatality"""
        self.round_active = False
        
        # Ativar a janela de Fatality
        self.fatality_manager.trigger_finish_him_state(loser, winner)
    
    def _on_round_timeout(self, p1: Fighter, p2: Fighter):
        """Chamado quando o tempo do round espirou"""
        print("[TIMEOUT] Tempo expirou!")
        self.round_active = False
        
        # Vencedor é quem tem mais vida
        if p1.current_health > p2.current_health:
            print(f"★ {p1.name} vence por vida!")
        elif p2.current_health > p1.current_health:
            print(f"★ {p2.name} vence por vida!")
        else:
            print("★ Empate!")
    
    def try_execute_fatality(self, winner: Fighter, loser: Fighter, fatality_index: int = 0) -> bool:
        """
        Tenta executar um fatality
        
        Args:
            winner: Lutador executando
            loser: Lutador recebendo
            fatality_index: Qual dos 2 fatalities
        
        Returns:
            True se foi executado
        """
        return self.fatality_manager.validate_and_execute_fatality(winner, loser, fatality_index)
    
    def reset(self, p1: Fighter, p2: Fighter):
        """Reseta o combate para um novo round"""
        p1.reset()
        p2.reset()
        
        # Reposicionar
        p1.x = GAME_WIDTH // 4
        p1.y = GAME_HEIGHT - 120
        p1.ground_position_y = p1.y
        p1.facing_right = True
        
        p2.x = (GAME_WIDTH * 3) // 4
        p2.y = GAME_HEIGHT - 120
        p2.ground_position_y = p2.y
        p2.facing_right = False
        
        self.round_time = self.max_round_time
        self.round_active = True
        self.fatality_manager.reset()
