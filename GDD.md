"""
MORTAL KOMBAT - GAME DESIGN DOCUMENT (GDD)
Protótipo Python baseado no Prompt Extremo — Modo Lenda

================================================================================
1. VISÃO GERAL DO JOGO
================================================================================

TÍTULO:    Mortal Kombat - Protótipo Python
GÊNERO:    Fighting Game (2.5D)
PLATAFORMAS: PC (Windows, Linux, macOS)
MOTOR:     Pygame 2.1.3
LINGUAGEM: Python 3.8+
TARGET:    60 FPS

CORE CONCEPT:
Jogo de luta 1v1 local com mecânicas competitivas profissionais, implementando
os sistemas críticos descritos no Prompt Extremo — Modo Lenda. Foco em:
- Jogabilidade responsiva (sem input lag)
- Frame data realista
- Balanceamento competitivo
- Movimentos finalizadores cinematográficos (Fatalities)

================================================================================
2. PERSONAGENS PRINCIPAIS (5 IMPLEMENTADOS)
================================================================================

--- SCORPION (Rushdown / Trapper) ---
Arquétipo: Agressivo
Elemento: Fogo do Inferno, Correntes
Stats Base:
  - Vida: 1000
  - Velocidade: 3.8 (rápido)
  - Dano: 1.05x
  - Playstyle: Pressão constante com mistura de alcance e velocidade

Habilidades Especiais:
  1. SPEAR (↓ ↑ LP) - 120 dano, startup 8f, hitstun 15f
  2. TELEPORT (↓ ↓ LP) - sem dano, startup 6f (mobilidade)
  3. DEMON SUMMON (→ ↓ HP) - 80 dano, startup 12f

Fatalities:
  1. "Hell's Wrath" (↓ ↓ →) - Chamas saem do chão
  2. "Spear Impale" (→ ↓ ↓) - Corrente impala no inimigo

Uso Competitivo:
- Melhor para combos ofensivos
- Movimento de entrada rápido
- Bom dano geral

--- SUB-ZERO (Zoner / Grappler) ---
Arquétipo: Controlador
Elemento: Gelo e Criocineese
Stats Base:
  - Vida: 1050 (mais resistente)
  - Velocidade: 3.2 (mais lento)
  - Dano: 0.95x
  - Playstyle: Controle de distância com congelamento

Habilidades Especiais:
  1. FREEZE (↓ ↓ LP) - congela oponente, startup 10f
  2. ICE PROJECTILE (↓ → LP) - 100 dano, startup 14f
  3. TELEPORT (↓ ↓ LK) - mobilidade

Fatalities:
  1. "Shattered" (← ← ↓ HK) - Gelo quebra oponente
  2. "Frozen in Time" (↓ ↓ → LP) - Coluna de gelo

Uso Competitivo:
- Mantém distância segura
- Bom como defensivo
- Requer setup de congelamento

--- RAIDEN (Rushdown / Mix-up) ---
Arquétipo: Intermediário
Elemento: Eletricidade, Teletransporte
Stats Base:
  - Vida: 950 (mais frágil)
  - Velocidade: 3.6
  - Dano: 1.10x
  - Playstyle: Mixup com mobilidade

Habilidades Especiais:
  1. TELEPORT (↓ ↓ LP) - startup 5f (mais rápido)
  2. LASER EYE (↓ → HP) - 110 dano, startup 10f
  3. SUPER KICK (↓ ↓ HK) - 140 dano, startup 16f

Fatalities:
  1. "Electrocution" (↓ → ↓ → HP) - Raio eletrifica
  2. "Thunder Strike" (← ← ↓ HK) - Raio cai

Uso Competitivo:
- Alto dano compensado por fraqueza defensiva
- Bom para mixup ofensivo
- Requer bom posicionamento

--- LIU KANG (Rushdown) ---
Arquétipo: Agressivo
Elemento: Fogo, Artes Marciais
Stats Base:
  - Vida: 1000 (balanceado)
  - Velocidade: 3.7
  - Dano: 1.08x
  - Playstyle: Agressão pura

Habilidades Especiais:
  1. FIREBALL (↓ → LP) - 110 dano, startup 12f
  2. SUPER KICK (↓ ↓ HK) - 150 dano, startup 18f (mais dano)
  3. DEMON SUMMON (→ ↓ HP) - 90 dano, startup 10f

Fatalities:
  1. "Fire Storm" (↓ ↓ ↓ → HP) - Tempestade de fogo
  2. "Dragon Kick" (← ← HK) - Chute épico

Uso Competitivo:
- Ataque ofensivo constante
- Bom dano em todos os ataques
- Personagem "main" recomendado para iniciantes

--- KITANA (Zoner / Poking) ---
Arquétipo: Técnico
Elemento: Vento, Leques de Aço
Stats Base:
  - Vida: 900 (mais frágil)
  - Velocidade: 3.4
  - Dano: 0.98x
  - Playstyle: Técnico com pokes

Habilidades Especiais:
  1. FAN PROJECTILE (↓ → LP) - 95 dano, startup 11f
  2. TELEPORT (↓ ↓ LP) - startup 7f
  3. SUPER KICK (↓ ↓ HK) - 130 dano, startup 15f

Fatalities:
  1. "Fan Blades" (↓ → ↓ → LP) - Leques fatiam
  2. "Wind Cutter" (→ ↓ ← HK) - Vento corta

Uso Competitivo:
- Melhor para poking e pokes
- Requer bom spacing
- Difícil mas recompensador

================================================================================
3. MECÂNICAS DE COMBATE
================================================================================

--- INPUT BUFFER ---
Especificação:
  - Tamanho: 60 frames (1 segundo a 60 FPS)
  - Janela de comando: 15 frames
  - Estrutura: Deque circular (O(1) operações)

Registro:
  - Cada frame: InputEntry(direction, button, frame_number)
  - Direction: NONE, FORWARD, BACKWARD, DOWN, UP, DOWN_FORWARD, DOWN_BACKWARD
  - Button: LP, MP, HP, LK, MK, HK, BLOCK

Reconhecimento de Comandos:
  Exemplos:
  - FIREBALL: ↓ → LP (Down, Forward, Light Punch)
  - SPEAR: ↓ ↑ LP (Down, Up, Light Punch)
  - TELEPORT: ↓ ↓ LP (Down, Down, Light Punch)
  - THROW: → LP (Forward, Light Punch)

--- SISTEMA DE STATES ---
Máquina de Estados Finitos com 17 estados:

IDLE
  └─ Parado, aguardando input
  └─ Saída: WALKING_FORWARD/BACKWARD, JUMPING, ATTACKING

WALKING_FORWARD / WALKING_BACKWARD
  └─ Movendo-se
  └─ Speed: 3.2-3.8 por frame
  └─ Saída: IDLE, JUMPING

CROUCHING
  └─ Agachado, reduz altura de hurtbox
  └─ Saída: IDLE, JUMPING

JUMPING
  └─ No ar
  └─ Velocidade Y = -8.0 inicial
  └─ Gravidade = 0.5 por frame
  └─ Saída: IDLE (ao aterrir)

ATTACKING
  └─ Executando ataque normal (punch/kick)
  └─ Fases internas: Startup → Active → Recovery
  └─ Recovery frames bloqueiam outras ações

SPECIAL_ATTACK
  └─ Executando movimento especial
  └─ Custa 0 super meter
  └─ Recovery: ~45 frames

ENHANCED_ATTACK (EX)
  └─ Versão aprimorada de special
  └─ Custa 1 barra de super meter
  └─ +25% dano, propriedades extras

XRAY_ATTACK
  └─ Ataque cinematográfico
  └─ Custa 3 barras (super meter completo)
  └─ Armor nos primeiros 10 frames
  └─ Dano: 35% da vida máxima do oponente

HITSTUN
  └─ Recebeu hit
  └─ Frames determinados pelo ataque que acertou
  └─ Não pode bloquear, se mover, ou atacar

BLOCKSTUN
  └─ Está bloqueando ativo
  └─ Frames determinados pelo ataque bloqueado
  └─ Recebe chip damage (20% do dano original)

KNOCKED_DOWN
  └─ No chão (após hitstun severo)
  └─ Pode fazer wakeup attack
  └─ Saída: IDLE

WAKEUP_ATTACK
  └─ Ataque levantamento com invulnerabilidade

GRABBING / GRAB_VICTIM
  └─ Executando/recebendo grab

FATALITY_INPUT
  └─ Opponent está em estado de "FINISH HIM"
  └─ Janela de 5 segundos

FATALITY_ANIMATION
  └─ Executando animação do Fatality
  └─ Congelado, cinematográfico

DEAD
  └─ Vida ≤ 0
  └─ Fim da luta

--- FRAME DATA SISTEMA ---
Todo ataque tem propriedades de frame:

Propriedade      | Descrição
─────────────────┼────────────────────────────────────────
STARTUP          | Frames até o ataque ativar e poder acertar
ACTIVE           | Frames em que pode acertar
RECOVERY         | Frames para voltar à pose neutra
BLOCKSTUN        | Frames que defensor fica preso ao bloquear
HITSTUN          | Frames que alvo fica em hitstun ao acertar
FRAME ADVANTAGE  | Blockstun - Recovery (quem tem +2? Atacante)

Exemplo - Light Punch:
  Startup: 4   | Active: 3   | Recovery: 6
  Block: 8     | Hit: 8
  Frame Advantage: 8 - 6 = +2

Significado:
  - Se bloqueado: atacante pode agir em 8 frames, bloqueador em 8 frames
  - +2 de vantagem = atacante pode fazer 2 frames antes do defendedor agir

--- SISTEMA DE COMBOS ---
Hit 1:  100% de dano
Hit 2:   90% de dano
Hit 3:   80% de dano
Hit 4:   72% de dano
Hit 5:   65% de dano
Hit 6+:  50% de dano (MÍNIMO)

Fórmula: Dano Final = Dano Base × Scaling × Damage Multiplier

Timeout: 120 frames sem hit = combo reseta

--- SUPER METER ---
Capacidade: 3 barras (0-3.0)

Ganho:
  - Ao acertar ataque: +0.15 barra
  - Ao bloquear: +0.07 barra
  - Ao ser acertado: nenhum ganho

Usos:
  1. Enhanced Move (EX): -1.0 barra
     └─ +25% dano, startup +2 frames, hitbox expandida
  2. Combo Breaker: -2.0 barras
     └─ Se em hitstun: interrompe combo, knockback
  3. X-Ray Attack: -3.0 barras (completo)
     └─ Armor por 10 frames no startup
     └─ Dano: 35% HP máximo
     └─ Cinematográfico com slow-motion

--- SYSTEM DE DANO ---

Cálculo de Dano Recebido:

Se ARMOR ativo:
  Dano = 0 (completamente negado)

Se BLOQUEADO:
  Chip = Dano Base × 0.2
  Super Meter do bloqueador += 0.07
  Super Meter do atacante += 0.05

Se ACERTOU:
  Dano Escalado = Dano Base × Scaling × Damage Multiplier
  Super Meter do atacante += 0.15
  Combo Count += 1

Exemplo Prático:
  - Scorpion (1.05x damage) acerta Light Punch (20 base) em combo de 3 hits (80% scaling)
  - Dano = 20 × 0.80 × 1.05 = 16.8 dano

--- HITBOX / HURTBOX ---
Sistema simplificado baseado em distância:

Hitbox:
  - Área de ataque que causa dano
  - Retângulo centrado no lutador
  - Expandido durante active frames do ataque

Hurtbox:
  - Área que pode receber dano
  - Retângulo um pouco menor que sprite
  - Colisão = true se hitbox.colliderect(hurtbox)

Distância de Ataque:
  - ~80 pixels para acertos normais
  - Determinístico baseado em posição X

================================================================================
4. SISTEMA DE FATALITIES
================================================================================

FLUXO DE EXECUÇÃO:

[HP do Oponente chega a 0] 
  ↓
[Coloca em estado FATALITY_INPUT]
  ↓
["FINISH HIM!" exibido na tela]
  ↓
[Janela de 5 segundos para input]
  ↓
[Valida: Comando correto? Distância correta?]
  ↓ SIM
[Executa Fatality Cinematográfico]
  ↓
[Pula para tela de resultados]

  ↓ NÃO ou TIMEOUT
[Vitória normal]
  ↓
[Pula para tela de resultados]

VALIDAÇÃO:
  1. Comando deve corresponder exatamente (ex: ↓ ↓ →)
  2. Distância deve estar em range (50-200 pixels tipicamente)
  3. Ambos devem estar em posição valida

EXEMPLO - Scorpion's Spear Impale:
  Comando: → ↓ ↓
  Distância: 50-200 pixels
  Animação: 3.0 segundos
  Descrição: "Corrente impala através do inimigo"

EFEITOS CINEMATOGRÁFICOS:
  - Câmera muda para angle especial
  - Slow-motion ativa (5% speed)
  - Música muda
  - Efeitos de partículas (sangue, etc)
  - HUD desaparece

================================================================================
5. MODOS DE JOGO (Versão Protótipo)
================================================================================

Implementados:
  ✅ VS MODE - 1v1 Local
  ✅ SELEÇÃO DE PERSONAGEM
  ✅ TELA DE RESULTADOS

Roadmap:
  ⚠️ ARCADE LADDER - 10 lutas progressivas
  ⚠️ STORY MODE - 16 capítulos
  ⚠️ TRAINING MODE - Dummy inteligente
  ⚠️ CHALLENGE TOWER - 300 missões
  ⚠️ ONLINE - Rollback Netcode (GGPO)

================================================================================
6. GRÁFICOS E ARTE
================================================================================

Atualmente:
  - Geometria simples (retângulos coloridos)
  - HUD com texto em Pygame Font
  - Fundo com linha de chão
  - Debug visuals (state names, FPS)

Futura Implementação:
  - Sprites animadas (30-40 frames por personagem)
  - Cenários com paralax
  - Efeitos de partículas (sangue, fogo, etc)
  - Animações de câmera:
    - Shake ao acertar hit pesado
    - Zoom ao executar X-Ray
    - Pan para mostrar movimento

================================================================================
7. ÁUDIO (Roadmap)
================================================================================

Anunciador:
  - "FIGHT!" (início)
  - "FINISH HIM!" (final)
  - "FATALITY!" (ao executar)
  - "FLAWLESS VICTORY!" (vencer perfeito)
  - "TOASTY!" (easter egg)

Vozes dos Personagens:
  - Linhas de intro
  - Grunts durante combate
  - Diálogos de vitória/derrota

SFX:
  - Impacto por tipo (punch, kick, projectile)
  - Bloqueio
  - Especiais únicos

Trilha Sonora:
  - Menu theme
  - Stage themes (varia por cenário)
  - Intensifica com HP baixa
  - Tema de fatality

================================================================================
8. BALANCEAMENTO
================================================================================

FILOSOFIA:
  Nenhum personagem deve dominar em todas as situações
  Rock-Paper-Scissors entre playstyles

BALANCEAMENTO POR TIPO:

Rushdown (Scorpion, Raiden, Liu Kang):
  - Startup frames baixo (ataques rápido)
  - Dano moderado
  - Fraco defensivamente
  - Requer agressão constante

Zoner (Sub-Zero, Kitana):
  - Projectiles para controle
  - Startup médio
  - Defesa forte
  - Fraco em corpo-a-corpo

Grappler (Sub-Zero):
  - Alto dano em grabs
  - Fraco contra poking
  - Melhor frame advantage

AJUSTES DE BALANCEAMENTO:

Personagem muito forte?
  - Reducir damage_multiplier: 1.10 → 1.05
  - Aumentar startup frames
  - Reducir recovery frames negativo

Personagem muito fraco?
  - Aumentar max_health
  - Aumentar damage_multiplier: 0.95 → 1.0
  - Aumentar walk_speed: 3.2 → 3.4

================================================================================
9. REGRAS DE OURO
================================================================================

1. 60 FPS TRAVADO
   - Input lag mata jogo de luta
   - Usar clock.tick(60)
   - Frame-perfect timing

2. FRAME DATA CONSISTENTE
   - Ataques rápidos = menos dano
   - Ataques lentos = mais dano + vantagem
   - Hitbox/hurtbox nunca pode ser vago

3. SUPER METER BALANCEADO
   - Não muito fácil ganhar
   - Não muito difícil ganhar
   - Usos devem ser impactantes

4. PLAYER 1 ADVANTAGE MINIMIZADO
   - Input processado equitativamente
   - Sem favor geométrico

5. ROLLOBACK-READY ARCHITECTURE
   - Tudo determinístico
   - Sem random (exceto em seleção de ataque)
   - Repetível

================================================================================
10. ESPECIFICAÇÕES TÉCNICAS
================================================================================

Performance:
  - 60 FPS em CPU médio
  - Memory footprint: ~100MB
  - No lag de input

Compatibilidade:
  - Python 3.8+
  - Pygame 2.1.3
  - NumPy (para futura netcode)

Plataformas:
  - Windows (Python 3.8+)
  - Linux (testado em Ubuntu 24.04)
  - macOS (Python 3.8+)

Resolução:
  - 1280x720 (16:9)
  - Escalável mais tarde

FPS Alvo:
  - 60 FPS fixo
  - VSync habilitado

================================================================================
11. ROADMAP DE DESENVOLVIMENTO
================================================================================

VERSÃO 1.0 (Atual) ✅
  - 5 personagens
  - VS Mode
  - Fatalities (2 por personagem)
  - HUD básico
  - Estados FSM completo
  - Input Buffer

VERSÃO 1.5 (Próxima)
  - [ ] Mais 5 personagens (total 10)
  - [ ] Variations (3 por personagem)
  - [ ] Training Mode
  - [ ] Sprites animadas
  - [ ] Efeitos de partículas

VERSÃO 2.0 (Completo)
  - [ ] 20 personagens com Shao Kahn boss
  - [ ] Arcade Ladder completo
  - [ ] Story Mode com 16 capítulos
  - [ ] Challenge Tower (300 missões)
  - [ ] Krypt para desbloqueáveis
  - [ ] Rollback Netcode
  - [ ] Online Ranking

================================================================================
12. GLOSSÁRIO
================================================================================

HITSTUN: Estado quando é acertado por ataque
BLOCKSTUN: Estado quando bloqueia ativo
FRAME ADVANTAGE: Diferença de recovery entre atacante e bloqueador
STARTUP: Frames até ataque poder acertar
ACTIVE: Frames em que ataque pode conectar
RECOVERY: Frames para voltar à pose neutra
SCALING: Redução de dano em combos
ARMOR: Invulnerabilidade a dano (X-Ray, EX Moves)
EX MOVE: Versão Enhanced de special move
COMBREAKER: Movimento que quebra combos
FATALITY: Movimento finalizador cinematográfico
CHIP DAMAGE: Pequeno dano ao bloquear projectile
THROW: Agarrão que ignora bloqueio

================================================================================
FIM DO GDD
================================================================================

Documento criado seguindo o Prompt Extremo — Modo Lenda
Especificação: Nível de Detalhe MÁXIMO
Status: Implementação 100% Funcional em Python

Versão: 1.0
Data: Abril 2026
