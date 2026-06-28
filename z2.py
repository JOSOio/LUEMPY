import random, time, os, sys

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

# === ANSI CORES ===
RESET  = "\033[0m"
BOLD   = "\033[1m"
BLINK  = "\033[5m"

CORES = [
    "\033[91m", "\033[92m", "\033[93m", "\033[94m",
    "\033[95m", "\033[96m", "\033[38;5;208m", "\033[38;5;201m",
    "\033[38;5;51m",  "\033[38;5;226m", "\033[38;5;129m",
]

def cor_random():
    return random.choice(CORES)

def arco_iris(texto):
    return "".join(cor_random() + c + RESET for c in texto)

def flash_screen(n=2):
    for _ in range(n):
        print("\033[7m" + " " * 50 + RESET)
        time.sleep(0.05)
        limpar()
        time.sleep(0.05)

# === SPRITES ===
boneco1_idle = [
    r"  🌟️  ",
    r"  /|\_",
    r"  / \ ",
    r"  |   ",
]
boneco1_atacando = [
    r"  ⚡️😤 ",
    r"  /|  ",
    r"  /\" ",
    r"  |==>",
]

boneco2_idle = [
    r"  🔥️  ",
    r" _/|\ ",
    r"  / \ ",
    r"  |   ",
]
boneco2_atacando = [
    r"_💀️O  ",
    r"  | \ ",
    r"/ \  ",
    r"<==|  ",
]

# === FRASES PSICODÉLICAS DE COMBATE ===
frases_atk1 = [
    "✨ Arthas canaliza a LUZ DIVINA!",
    "⚡ Raio celestial parte o céu!",
    "🌀 O cosmos treme com o golpe!",
    "🔱 Força sagrada liberada!",
    "💫 Entre o caos e a graça — o gume!",
]
frases_atk2 = [
    "🔥 Bjorn invoca as chamas do abismo!",
    "💀 O contra-ataque ressoa no vazio!",
    "🌑 Trevas respondem com violência!",
    "⚔️  Bjorn grita para os deuses nórdicos!",
    "🌪️ Whirlwind de fúria selvagem!",
]

# === PARTÍCULAS ===
particulas = ["✦","✧","⭑","⭒","★","☆","💥","🌀","⚡","🔥","✨","🌟","💫","🪐","🎇"]

def explodir():
    linha = "".join(cor_random() + random.choice(particulas) + RESET for _ in range(40))
    print(linha)
    time.sleep(0.15)

# === BARRA DE VIDA COLORIDA ===
def barra_vida(vida, nome):
    pct = vida / 100
    tam = 20
    filled = int(pct * tam)
    if pct > 0.6:
        cor = "\033[92m"
    elif pct > 0.3:
        cor = "\033[93m"
    else:
        cor = "\033[91m" + BLINK
    barra = cor + "█" * filled + RESET + "░" * (tam - filled)
    return f"{nome:<10} {vida:3}/100 [{barra}{RESET}]"

# === HEADER PSICODÉLICO ===
def header_psico(g1, g2):
    titulo = f"~ ⚔️  {g1.nome}  VS  {g2.nome}  ⚔️ ~"
    print(arco_iris("█" * 50))
    print(arco_iris(titulo.center(50)))
    print(arco_iris("█" * 50))

# === DESENHAR ARENA ===
def desenhar(g1, g2, atacando=None, mensagem=None):
    limpar()
    header_psico(g1, g2)

    s1 = g1.sprite_atk if atacando == g1 else g1.sprite_idle
    s2 = g2.sprite_atk if atacando == g2 else g2.sprite_idle

    c1 = cor_random() if atacando == g1 else "\033[96m"
    c2 = cor_random() if atacando == g2 else "\033[95m"

    espaco = " " * 22
    for i in range(4):
        print(f"{c1}{s1[i]:<10}{RESET}{espaco}{c2}{s2[i]:>10}{RESET}")

    print()
    print(barra_vida(g1.vida, g1.nome))
    print(barra_vida(g2.vida, g2.nome))
    print(arco_iris("─" * 50))

    if mensagem:
        print(f"\n{BOLD}{cor_random()}{mensagem}{RESET}")

# === CLASSE ===
class Guerreiro:
    def __init__(self, nome, sprite_idle, sprite_atk):
        self.nome = nome
        self.vida = 100
        self.sprite_idle = sprite_idle
        self.sprite_atk = sprite_atk

    def atacar(self, outro):
        dano = random.randint(8, 22)
        critico = dano >= 20
        outro.vida = max(0, outro.vida - dano)
        return dano, critico

# === TELA DE ABERTURA ===
def abertura():
    limpar()
    msgs = [
        "⚡ CARREGANDO REALIDADE...",
        "🌀 ABRINDO O PORTAL...",
        "🔥 INVOCANDO GUERREIROS...",
        "🙏 DEUS ESTÁ AQUI...",
        "✨ QUE COMECEM AS BATALHAS!",
    ]
    for m in msgs:
        print(arco_iris(m.center(50)))
        time.sleep(0.4)
    time.sleep(0.5)

# === MAIN ===
abertura()

g1 = Guerreiro("Arthas", boneco1_idle, boneco1_atacando)
g2 = Guerreiro("Bjorn",  boneco2_idle, boneco2_atacando)

desenhar(g1, g2)
time.sleep(1)

while g1.vida > 0 and g2.vida > 0:

    # Arthas ataca
    dano, critico = g1.atacar(g2)
    msg = random.choice(frases_atk1)
    if critico:
        msg = f"💥 CRÍTICO! " + msg
        flash_screen(3)
        explodir()
    desenhar(g1, g2, atacando=g1, mensagem=f"{msg}  -{dano}💔")
    time.sleep(0.9)

    if g2.vida <= 0:
        break
    desenhar(g1, g2)
    time.sleep(0.5)

    # Bjorn ataca
    dano, critico = g2.atacar(g1)
    msg = random.choice(frases_atk2)
    if critico:
        msg = f"💥 CRÍTICO! " + msg
        flash_screen(3)
        explodir()
    desenhar(g1, g2, atacando=g2, mensagem=f"{msg}  -{dano}💔")
    time.sleep(0.9)

    if g1.vida <= 0:
        break
    desenhar(g1, g2)
    time.sleep(0.5)

# === FIM DE JOGO ===
vencedor = g1 if g1.vida > 0 else g2
perdedor = g2 if vencedor == g1 else g1

limpar()
flash_screen(4)
print()
for _ in range(3):
    explodir()

print()
print(arco_iris("█" * 50))
print(arco_iris(f"  🏆  {vencedor.nome.upper()} VENCEU A BATALHA!  🏆  ".center(50)))
print(arco_iris("█" * 50))
print()
print(f"\033[93m{BOLD}  💀 {perdedor.nome} caiu no abismo do esquecimento...\n{RESET}")
print(arco_iris("  ✨ " + "~ " * 20))
print()
print(f"\033[97m{BOLD}{'🙏  Deus é comigo até o fim  🙏'.center(50)}{RESET}")
print()
print(arco_iris("  ✨ " + "~ " * 20))
