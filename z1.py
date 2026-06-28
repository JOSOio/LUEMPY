import random, time, os

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

boneco1_idle = [
    r" 🙂️ ",
    r" /|\_",
    r" / \ ",
    r" | ",
]

boneco1_atacando = [
    r" 😐️_",
    r" /| ",
    r"  /\"",
    r" |==>",
]

boneco2_idle = [
    r" 😡️ ",
    r" _/|\ ",
    r" / \ ",
    r" | ",
]

boneco2_atacando = [
    r"_🤬️O ",
    r" | \ ",
    r"/ \ ",
    r"<==| ",
]

class Guerreiro:
    def __init__(self, nome, sprite_idle, sprite_atk):
        self.nome = nome
        self.vida = 100
        self.sprite_idle = sprite_idle
        self.sprite_atk = sprite_atk

    def atacar(self, outro):
        dano = random.randint(8, 18)
        outro.vida = max(0, outro.vida - dano)
        return dano

def desenhar(g1, g2, atacando=None):
    limpar()
    print("="*50)
    print(f"{g1.nome:^23} VS {g2.nome:^23}")
    print("="*50)

    s1 = g1.sprite_atk if atacando == g1 else g1.sprite_idle
    s2 = g2.sprite_atk if atacando == g2 else g2.sprite_idle

    for i in range(4):
        linha_esq = s1[i]
        linha_dir = s2[i]
        espaco = " " * 30
        print(f"{linha_esq:<10}{espaco}{linha_dir:>10}")

    print()
    barra1 = "█" * (g1.vida // 5)
    barra2 = "█" * (g2.vida // 5)
    print(f"Vida {g1.vida:3}/100 [{barra1:<20}]")
    print(f"Vida {g2.vida:3}/100 [{barra2:<20}]")
    print("="*50)

g1 = Guerreiro("Arthas", boneco1_idle, boneco1_atacando)
g2 = Guerreiro("Bjorn", boneco2_idle, boneco2_atacando)

desenhar(g1, g2)
time.sleep(1)

while g1.vida > 0 and g2.vida > 0:
    # Arthas ataca
    dano = g1.atacar(g2)
    desenhar(g1, g2, atacando=g1)
    print(f">> {g1.nome} golpeia com a espada! -{dano}")
    time.sleep(0.8)

    if g2.vida <= 0: break
    desenhar(g1, g2)
    time.sleep(0.4)

    # Bjorn ataca
    dano = g2.atacar(g1)
    desenhar(g1, g2, atacando=g2)
    print(f">> {g2.nome} contra-ataca! -{dano}")
    time.sleep(0.8)

    if g1.vida <= 0: break
    desenhar(g1, g2)
    time.sleep(0.4)

vencedor = g1 if g1.vida > 0 else g2
desenhar(g1, g2)
print(f"\n🏆 {vencedor.nome} venceu!")
print("Deus é comigo até o fim")
