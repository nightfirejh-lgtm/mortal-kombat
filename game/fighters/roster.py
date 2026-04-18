"""
MORTAL KOMBAT - Roster de Personagens
Implementação de 5 lutadores do roster
"""

from game.fighters.fighter_base import Fighter, FatalityData
from game.enums import SpecialMove, GAME_WIDTH, GAME_HEIGHT

class Scorpion(Fighter):
    """
    Scorpion - Rushdown / Trapper
    Poder: Fogo do Inferno, Correntes
    Playstyle: Agressivo
    """
    
    def __init__(self, x: float, y: float, is_player1: bool = True):
        super().__init__("Scorpion", x, y, is_player1)
        
        # Stats customizados
        self.max_health = 1000
        self.current_health = 1000
        self.walk_speed = 3.8  # Um pouco mais rápido
        self.damage_multiplier = 1.05  # 5% mais dano
        self.color = (200, 50, 50)  # Vermelho
        
        # Movimentos especiais
        self.special_moves = {
            SpecialMove.SPEAR: {"damage": 120, "startup": 8, "hitstun": 15},
            SpecialMove.TELEPORT: {"damage": 0, "startup": 6, "hitstun": 0},  # Teleport não dá dano
            SpecialMove.DEMON_SUMMON: {"damage": 80, "startup": 12, "hitstun": 12},
        }
    
    def _initialize_fatalities(self):
        return [
            FatalityData(
                name="Hell's Wrath",
                command="↓ ↓ →",
                min_distance=50,
                max_distance=150,
                animation_duration=3.5,
                description="Scorpion invoca chamas do inferno para consumir o oponente"
            ),
            FatalityData(
                name="Spear Impale",
                command="→ ↓ ↓",
                min_distance=50,
                max_distance=200,
                animation_duration=3.0,
                description="Scorpion crava sua corrente através do inimigo"
            )
        ]

class SubZero(Fighter):
    """
    Sub-Zero - Zoner / Grappler
    Poder: Gelo e Criocineese
    Playstyle: Controlador
    """
    
    def __init__(self, x: float, y: float, is_player1: bool = True):
        super().__init__("Sub-Zero", x, y, is_player1)
        
        # Stats customizados
        self.max_health = 1050
        self.current_health = 1050
        self.walk_speed = 3.2  # Um pouco mais lento
        self.damage_multiplier = 0.95
        self.color = (50, 150, 200)  # Azul gelo
        
        # Movimentos especiais
        self.special_moves = {
            SpecialMove.FREEZE: {"damage": 0, "startup": 10, "hitstun": 0},  # Congela
            SpecialMove.FIREBALL: {"damage": 100, "startup": 14, "hitstun": 10},  # Bola de gelo
            SpecialMove.TELEPORT: {"damage": 0, "startup": 6, "hitstun": 0},
        }
    
    def _initialize_fatalities(self):
        return [
            FatalityData(
                name="Shattered",
                command="← ← ↓ HK",
                min_distance=50,
                max_distance=150,
                animation_duration=3.5,
                description="Sub-Zero congela o oponente e o quebra em pedaços de gelo"
            ),
            FatalityData(
                name="Frozen in Time",
                command="↓ ↓ → LP",
                min_distance=75,
                max_distance=200,
                animation_duration=3.0,
                description="Sub-Zero cria uma coluna de gelo que congela o inimigo"
            )
        ]

class Raiden(Fighter):
    """
    Raiden - Rushdown / Mix-up
    Poder: Eletricidade e Teletransporte
    Playstyle: Intermediário
    """
    
    def __init__(self, x: float, y: float, is_player1: bool = True):
        super().__init__("Raiden", x, y, is_player1)
        
        # Stats customizados
        self.max_health = 950
        self.current_health = 950
        self.walk_speed = 3.6
        self.damage_multiplier = 1.1  # 10% mais dano
        self.color = (100, 180, 255)  # Azul elétrico
        
        # Movimentos especiais
        self.special_moves = {
            SpecialMove.TELEPORT: {"damage": 0, "startup": 5, "hitstun": 0},
            SpecialMove.LASER_EYE: {"damage": 110, "startup": 10, "hitstun": 14},
            SpecialMove.SUPER_KICK: {"damage": 140, "startup": 16, "hitstun": 18},
        }
    
    def _initialize_fatalities(self):
        return [
            FatalityData(
                name="Electrocution",
                command="↓ → ↓ → HP",
                min_distance=50,
                max_distance=150,
                animation_duration=3.5,
                description="Raiden lança raios de eletricidade que consomem o oponente"
            ),
            FatalityData(
                name="Thunder Strike",
                command="← ← ↓ HK",
                min_distance=75,
                max_distance=180,
                animation_duration=3.0,
                description="Um raio caindo do céu aniquila o adversário"
            )
        ]

class LiuKang(Fighter):
    """
    Liu Kang - Rushdown
    Poder: Fogo e Artes Marciais
    Playstyle: Agressivo
    """
    
    def __init__(self, x: float, y: float, is_player1: bool = True):
        super().__init__("Liu Kang", x, y, is_player1)
        
        # Stats customizados
        self.max_health = 1000
        self.current_health = 1000
        self.walk_speed = 3.7
        self.damage_multiplier = 1.08
        self.color = (200, 100, 50)  # Laranja/fogo
        
        # Movimentos especiais
        self.special_moves = {
            SpecialMove.FIREBALL: {"damage": 110, "startup": 12, "hitstun": 12},
            SpecialMove.SUPER_KICK: {"damage": 150, "startup": 18, "hitstun": 20},
            SpecialMove.DEMON_SUMMON: {"damage": 90, "startup": 10, "hitstun": 10},
        }
    
    def _initialize_fatalities(self):
        return [
            FatalityData(
                name="Fire Storm",
                command="↓ ↓ ↓ → HP",
                min_distance=50,
                max_distance=150,
                animation_duration=3.5,
                description="Liu Kang invoca uma tempestade de fogo que queima o oponente"
            ),
            FatalityData(
                name="Dragon Kick",
                command="← ← HK",
                min_distance=75,
                max_distance=180,
                animation_duration=3.0,
                description="Liu Kang executa um chute espetacular que vaporiza o adversário"
            )
        ]

class Kitana(Fighter):
    """
    Kitana - Zoner / Poking
    Poder: Leques de Aço e Vento
    Playstyle: Técnico
    """
    
    def __init__(self, x: float, y: float, is_player1: bool = True):
        super().__init__("Kitana", x, y, is_player1)
        
        # Stats customizados
        self.max_health = 900
        self.current_health = 900
        self.walk_speed = 3.4
        self.damage_multiplier = 0.98
        self.color = (150, 100, 200)  # Roxo/azul
        
        # Movimentos especiais
        self.special_moves = {
            SpecialMove.BOOMERANG: {"damage": 95, "startup": 11, "hitstun": 8},
            SpecialMove.TELEPORT: {"damage": 0, "startup": 7, "hitstun": 0},
            SpecialMove.SUPER_KICK: {"damage": 130, "startup": 15, "hitstun": 16},
        }
    
    def _initialize_fatalities(self):
        return [
            FatalityData(
                name="Fan Blades",
                command="↓ → ↓ → LP",
                min_distance=50,
                max_distance=150,
                animation_duration=3.5,
                description="Kitana lança seus leques mortais que fatiam o inimigo"
            ),
            FatalityData(
                name="Wind Cutter",
                command="→ ↓ ← HK",
                min_distance=75,
                max_distance=180,
                animation_duration=3.0,
                description="Uma rajada de vento cortante destrói o oponente"
            )
        ]
