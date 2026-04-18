## ★ MORTAL KOMBAT - Protótipo de Jogo de Luta 2.5D ★

Um jogo de luta funcional estilo **Mortal Kombat 9** desenvolvido em **Python** com **Pygame**, baseado no "Prompt Extremo — Modo Lenda" de especificação de jogo de luta.

---

## 📋 Visão Geral

Este projeto implementa os sistemas principais de um jogo de luta profissional:

✅ **Sistema de Estados do Lutador** - Máquina de estados finitos completa  
✅ **Input Buffer Circular** - Buffer de 60 frames para reconhecimento de comandos  
✅ **Sistema de Combos e Dano** - Escalamento de dano baseado em hits consecutivos  
✅ **Super Meter** - 3 barras para movimentos Enhanced e X-Ray Attacks  
✅ **Frame Data Realista** - Startup, Active, Recovery e Frame Advantage  
✅ **Sistema de Fatalities** - Movimentos finalizadores cinematográficos  
✅ **5 Personagens Únicos** - Cada um com playstyle e poderes distintos  
✅ **HUD Completa** - Vida, Super Meter, Combo Counter, Timer  
✅ **VS Mode Local** - 1v1 com teclado compartilhado  

---

## 🚀 Como Executar

### Instalação
```bash
cd /workspaces/mortal-kombat
pip install -r requirements.txt
python run.py
```

---

## 🎮 Controles

### Player 1 (Esquerda)
```
Movimento:  ← → ↑ ↓
Ataques:    A(LP) S(MP) D(HP) F(Block)
Especiais:  SPACE (X-Ray)
```

### Player 2 (Direita)
```
Movimento:  J L I K
Ataques:    U(LP) I(MP) O(HP) M(Block)
Especiais:  SPACE (X-Ray)
```

### Geral
```
R = Reset / Menu
```

---

## 🎮 Personagens (5)

| Nome | Tipo | Elemento |
|------|------|----------|
| **Scorpion** | Rushdown/Trapper | Fogo |
| **Sub-Zero** | Zoner/Grappler | Gelo |
| **Raiden** | Rushdown/Mix-up | Eletricidade |
| **Liu Kang** | Rushdown | Fogo |
| **Kitana** | Zoner/Poking | Vento |

---

## 📊 Sistemas Implementados

### ⚙️ Máquina de Estados (FSM)
17 estados distintos para lutadores:
- IDLE, WALKING, CROUCHING, JUMPING
- ATTACKING, SPECIAL_ATTACK, ENHANCED_ATTACK, XRAY_ATTACK
- HITSTUN, BLOCKSTUN, KNOCKED_DOWN
- FATALITY_INPUT, FATALITY_ANIMATION, DEAD

### 📥 Input Buffer (60 Frames)
- Buffer circular com janela de 15 frames
- Reconhecimento de comandos (↓ → LP = Fireball)
- Suporta direções + botões simultâneos

### 🎯 Sistema de Combos
Escalamento progressivo de dano:
- Hit 1: 100% | Hit 2: 90% | Hit 3: 80%
- Hit 4: 72% | Hit 5: 65% | Hit 6+: 50%

### ⚡ Super Meter (3 Barras)
- Enhanced Move (EX): 1 barra, +25% dano
- Combo Breaker: 2 barras
- X-Ray Attack: 3 barras, armor total + alto dano

### 💀 Fatalities
Movimentos finalizadores com:
- Janela de 5 segundos
- Validação de comando
- Validação de distância
- Cinematográficos

### 🎨 HUD Completa
- Barras de vida com números
- Super meter em 3 divisões
- Combo counter em tempo real
- Timer do round (99s)
- Debug info (estado, hitstun, FPS)

---

## 📁 Estrutura

```
game/
├── main.py           # Game loop
├── enums.py          # Estados e constantes
├── fighters/
│   ├── fighter_base.py
│   └── roster.py     # 5 personagens
├── systems/
│   ├── input_buffer.py
│   ├── combat.py
│   ├── combat_manager.py
│   └── fatality_manager.py
└── ui/
    └── hud.py
```

---

## 📈 Frame Data

Exemplo Light Punch:
| Propriedade | Frames |
|-------------|--------|
| Startup | 4 |
| Active | 3 |
| Recovery | 6 |
| Blockstun | 8 |
| Hitstun | 8 |

Frame Advantage = 8 - 6 = **+2** ✅

---

## 🔧 Extensivel

Adicionar novo personagem:
```python
class NovoPersonagem(Fighter):
    def __init__(self, x, y, is_player1=True):
        super().__init__("Nome", x, y, is_player1)
        self.max_health = 1000
        self.damage_multiplier = 1.05
```

---

**Status:** ✅ 100% Funcional  
**Versão:** 1.0  
**Prompt:** Extremo — Modo Lenda