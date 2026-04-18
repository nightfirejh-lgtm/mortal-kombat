"""
MORTAL KOMBAT - Arquivo de Exemplos de Uso
Demonstra como usar os sistemas implementados
"""

# =============================================================================
# EXEMPLO 1: Criar uma instância de um lutador
# =============================================================================

from game.fighters.roster import Scorpion, SubZero
from game.enums import GAME_WIDTH, GAME_HEIGHT

# Criar dois lutadores
p1 = Scorpion(GAME_WIDTH // 4, GAME_HEIGHT - 120, is_player1=True)
p2 = SubZero((GAME_WIDTH * 3) // 4, GAME_HEIGHT - 120, is_player1=False)

print(p1)  # Output: Scorpion (HP: 1000/1000, Super: 0.0)
print(p2)  # Output: Sub-Zero (HP: 1050/1050, Super: 0.0)


# =============================================================================
# EXEMPLO 2: Acessar propriedades do lutador
# =============================================================================

# Acessar stats
print(f"Vida máxima: {p1.max_health}")
print(f"Vida atual: {p1.current_health}")
print(f"Super Meter: {p1.super_meter:.1f} / {p1.max_super_meter}")
print(f"Estado atual: {p1.current_state.name}")
print(f"Posição: ({p1.x}, {p1.y})")
print(f"Velocidade: ({p1.velocity_x}, {p1.velocity_y})")


# =============================================================================
# EXEMPLO 3: Executar ações de movimento
# =============================================================================

from game.enums import InputDirection

# Mover para frente
p1.move(InputDirection.FORWARD)
print("Player 1 está caminhando para frente")

# Pular
p1.jump()
print("Player 1 pulou!")

# Agachar
p1.crouch()
print("Player 1 está agachado")

# Sair de agachar
p1.stand()
print("Player 1 se levantou")


# =============================================================================
# EXEMPLO 4: Usar Input Buffer
# =============================================================================

from game.enums import InputButton, InputDirection

# Registrar inputs do buffer
p1.input_buffer.record_input(InputDirection.DOWN, InputButton.NONE)
p1.input_buffer.record_input(InputDirection.FORWARD, InputButton.NONE)
p1.input_buffer.record_input(InputDirection.NONE, InputButton.LP)

# Verificar se foi executado um comando (Fireball: ↓ → LP)
if p1.input_buffer.check_fireball_command():
    print("Fireball detectado!")


# =============================================================================
# EXEMPLO 5: Sistema de Super Meter e X-Ray
# =============================================================================

# Ganhar super meter
p1.gain_super_meter(0.5)
print(f"Super Meter de P1: {p1.super_meter}")

# Chegar a 3 barras
p1.super_meter = 3.0

# Executar X-Ray Attack
if p1.execute_xray():
    print(f"★ {p1.name} executa X-RAY ATTACK! ★")
    print(f"Super Meter após: {p1.super_meter}")
else:
    print("Não há super meter suficiente!")


# =============================================================================
# EXEMPLO 6: Sistema de Dano
# =============================================================================

# Aplicar dano normal
p2.apply_damage(50, is_blocked=False)
print(f"Vida de P2 após dano: {p2.current_health}")

# Aplicar dano bloqueado (chip damage)
p1.apply_damage(100, is_blocked=True)
print(f"P1 bloqueou! Chip damage: 20 (100 * 0.2)")
print(f"Vida de P1: {p1.current_health}")


# =============================================================================
# EXEMPLO 7: Sistema de Combos
# =============================================================================

# Simular combo
p1.combo_system.on_hit()  # Hit 1
print(f"Combo: {p1.combo_system.get_combo_count()} hit(s)")
print(f"Scaling: {p1.combo_system.get_damage_scaling():.0%}")

p1.combo_system.on_hit()  # Hit 2
print(f"Combo: {p1.combo_system.get_combo_count()} hit(s)")
print(f"Scaling: {p1.combo_system.get_damage_scaling():.0%}")

p1.combo_system.on_hit()  # Hit 3
print(f"Combo: {p1.combo_system.get_combo_count()} hit(s)")
print(f"Scaling: {p1.combo_system.get_damage_scaling():.0%}")


# =============================================================================
# EXEMPLO 8: Hitstun e Blockstun
# =============================================================================

# Colocar em hitstun
p2.receive_hitstun(15)  # 15 frames de hitstun
print(f"P2 em hitstun: {p2.hitstun_frames_remaining} frames")
print(f"P2 pode atacar? {p2.can_act()}")  # False

# Coloquar em blockstun
p2.receive_blockstun(10)
print(f"P2 em blockstun: {p2.blockstun_frames_remaining} frames")


# =============================================================================
# EXEMPLO 9: Fatalities
# =============================================================================

# Verificar fatalities disponíveis
print(f"Fatalities de {p1.name}:")
for i, fatality in enumerate(p1.fatalities):
    print(f"  {i+1}. {fatality.name} - Comando: {fatality.command}")

# Executar fatality
if len(p1.fatalities) > 0:
    fatality_data = p1.fatalities[0]
    print(f"\nFatality selecionado: {fatality_data.name}")
    print(f"Descrição: {fatality_data.description}")


# =============================================================================
# EXEMPLO 10: Combat Manager
# =============================================================================

from game.systems.combat_manager import CombatManager

# Criar gerenciador de combate
combat = CombatManager()

# Resetar lutadores
p1.reset()
p2.reset()

# Fazer update do combate
delta_time = 1.0 / 60.0  # 1 frame de 60 FPS
combat.update(p1, p2, delta_time)

print(f"Round time restante: {combat.round_time:.1f}s")
print(f"Round ativo: {combat.round_active}")


# =============================================================================
# EXEMPLO 11: Frame Data
# =============================================================================

from game.systems.combat import FrameData, AttackData

# Criar dados de um ataque
light_punch = AttackData(
    name="Light Punch",
    base_damage=20,
    startup_frames=4,
    active_frames=3,
    recovery_frames=6,
    blockstun_frames=8,
    hitstun_frames=8
)

# Calcular propriedades
startup = FrameData.get_startup_lag(light_punch)
total = FrameData.get_total_frames(light_punch)
frame_advantage = FrameData.calculate_frame_advantage(light_punch)

print(f"Ataque: {light_punch.name}")
print(f"Startup: {startup} frames")
print(f"Total: {total} frames")
print(f"Frame Advantage: {frame_advantage:+d}")


# =============================================================================
# EXEMPLO 12: HUD e Renderização
# =============================================================================

import pygame
from game.ui.hud import HUD

# Inicializar Pygame
pygame.init()
screen = pygame.display.set_mode((1280, 720))
hud = HUD(1280, 720)

# Renderizar HUD (em um loop real)
hud.draw_all(screen, p1, p2, round_timer=99.0)

pygame.display.flip()
print("HUD renderizado!")


# =============================================================================
# game Loop Completo Simplificado
# =============================================================================

def simple_game_loop():
    """Loop de jogo mini simplificado"""
    from game.main import MortalKombatGame
    
    game = MortalKombatGame()
    
    # Selecionar personagens automaticamente
    game.selection_confirmed_p1 = True
    game.selection_confirmed_p2 = True
    game.p1_selected_index = 0
    game.p2_selected_index = 1
    
    game._start_fight()
    
    # Simular 10 frames
    for frame in range(10):
        game.update()
        game.draw()
    
    print("Simulação completada!")

# Descomente para rodar:
# simple_game_loop()


# =============================================================================
# REFERÊNCIA RÁPIDA
# =============================================================================

"""
LEITURA RÁPIDA:

Fighter Properties:
  fighter.current_health         # Vida atual
  fighter.max_health             # Vida máxima
  fighter.super_meter            # Barras (0-3)
  fighter.current_state          # Estado FSM
  fighter.combo_system.get_combo_count()  # Hits em combo
  fighter.input_buffer           # Buffer de 60 frames
  fighter.blocking               # Bloqueando?
  fighter.is_crouching           # Agachado?
  fighter.is_jumping             # Pulando?

Fighter Methods:
  fighter.move(direction)        # Mover
  fighter.jump()                 # Pular
  fighter.crouch()               # Agachar
  fighter.stand()                # Levantar
  fighter.block()                # Bloquear
  fighter.unblock()              # Desbloquear
  fighter.apply_damage(dmg)      # Receber dano
  fighter.receive_hitstun(frames)    # Hitstun
  fighter.receive_blockstun(frames)  # Blockstun
  fighter.execute_xray()         # X-Ray Attack
  fighter.execute_special_move()     # Movimento especial
  fighter.can_act()              # Pode fazer ação?
  fighter.reset()                # Resetar lutador
  fighter.update(delta_time)     # Update por frame

Input Buffer:
  fighter.input_buffer.record_input(dir, btn)
  fighter.input_buffer.check_fireball_command()
  fighter.input_buffer.check_spear_command()
  fighter.input_buffer.check_teleport_command()

States (FighterState enum):
  IDLE, WALKING_FORWARD, WALKING_BACKWARD
  CROUCHING, JUMPING
  ATTACKING, SPECIAL_ATTACK, ENHANCED_ATTACK, XRAY_ATTACK
  HITSTUN, BLOCKSTUN, KNOCKED_DOWN
  FATALITY_INPUT, FATALITY_ANIMATION, DEAD

Enums:
  InputDirection: NONE, FORWARD, BACKWARD, UP, DOWN, etc
  InputButton: LP, MP, HP, LK, MK, HK, BLOCK
  SpecialMove: FIREBALL, SPEAR, FREEZE, TELEPORT, etc
"""
