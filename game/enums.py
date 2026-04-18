"""
MORTAL KOMBAT - Enumerações e Constantes
Baseado no Prompt Extremo — Modo Lenda
"""

from enum import Enum, auto

class FighterState(Enum):
    """Estados possíveis de um lutador"""
    IDLE = auto()
    WALKING_FORWARD = auto()
    WALKING_BACKWARD = auto()
    CROUCHING = auto()
    JUMPING = auto()
    ATTACKING = auto()
    SPECIAL_ATTACK = auto()
    ENHANCED_ATTACK = auto()
    XRAY_ATTACK = auto()
    HITSTUN = auto()
    BLOCKSTUN = auto()
    KNOCKED_DOWN = auto()
    WAKEUP_ATTACK = auto()
    GRABBING = auto()
    GRAB_VICTIM = auto()
    FATALITY_INPUT = auto()
    FATALITY_ANIMATION = auto()
    DEAD = auto()

class InputDirection(Enum):
    """Direções de input"""
    NONE = 0
    FORWARD = 1
    BACKWARD = 2
    DOWN = 3
    UP = 4
    DOWN_FORWARD = 5
    DOWN_BACKWARD = 6
    UP_FORWARD = 7
    UP_BACKWARD = 8

class InputButton(Enum):
    """Botões de input"""
    NONE = 0
    LP = 1  # Light Punch
    MP = 2  # Medium Punch
    HP = 3  # Heavy Punch
    LK = 4  # Light Kick
    MK = 5  # Medium Kick
    HK = 6  # Heavy Kick
    BLOCK = 7

class SpecialMove(Enum):
    """Movimentos especiais por personagem"""
    FIREBALL = auto()
    SPEAR = auto()
    FREEZE = auto()
    TELEPORT = auto()
    BOOMERANG = auto()
    SWORD_FLIP = auto()
    DEMON_SUMMON = auto()
    LASER_EYE = auto()
    INVISIBILITY = auto()
    SUPER_KICK = auto()

# CONSTANTS
BUFFER_SIZE = 60
COMMAND_WINDOW = 15
GAME_WIDTH = 1280
GAME_HEIGHT = 720
FPS = 60
CORNER_DISTANCE = 100

# Dados de dano
DAMAGE_SCALING = [1.0, 0.90, 0.80, 0.72, 0.65, 0.50]
MIN_DAMAGE_SCALING = 0.50

# Super Meter
MAX_SUPER_METER = 3.0
METER_GAIN_ON_HIT = 0.15
METER_GAIN_ON_BLOCK = 0.07
EX_COST = 1.0
COMBO_BREAKER_COST = 2.0
XRAY_COST = 3.0

# Health
MAX_HEALTH = 1000

# Frame data commonly used
STARTUP_FRAMES = {
    'light_punch': 4,
    'medium_punch': 6,
    'heavy_punch': 8,
    'light_kick': 5,
    'medium_kick': 7,
    'heavy_kick': 10,
}

ACTIVE_FRAMES = {
    'light_punch': 3,
    'medium_punch': 4,
    'heavy_punch': 5,
    'light_kick': 4,
    'medium_kick': 5,
    'heavy_kick': 6,
}

RECOVERY_FRAMES = {
    'light_punch': 6,
    'medium_punch': 8,
    'heavy_punch': 12,
    'light_kick': 7,
    'medium_kick': 10,
    'heavy_kick': 14,
}

# X-Ray
XRAY_DAMAGE_PERCENT = 0.35
XRAY_ARMOR_FRAMES = 10

# Fatality
FATALITY_WINDOW = 5.0  # segundos
MIN_DISTANCE_FATALITY = 50
MAX_DISTANCE_FATALITY = 200
