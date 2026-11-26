import os
os.system ("Cls")
# Batalha Pokémon

print("=== ESCOLHA SEU POKEMON ===")
print("[1] Charmander")
print("[2] Squirtle")
print("[3] Bulbasaur")
print()

escolha = int(input("Digite sua escolha: "))

if escolha == 1:
    pokemon = "Charmander"
elif escolha == 2:
    pokemon = "Squirtle"
elif escolha == 3:
    pokemon = "Bulbasaur"
else:
    pokemon = "Charmander"
    print("Opção inválida! Você ficou com Charmander por padrão.")

print()
print("Você escolheu " + pokemon + "!")
print("O computador escolheu Pikachu!")

vida_jogador = 100
vida_computador = 100
fugiu = False

while vida_jogador > 0 and vida_computador > 0 and not fugiu:
    print()
    print("=== MENU DE BATALHA ===")
    print("Sua vida:", vida_jogador)
    print("Vida do computador:", vida_computador)
    print()
    print("[1] Atacar")
    print("[2] Curar")
    print("[3] Fugir")
    print()

    acao = int(input("Escolha sua ação: "))
    print()

    if acao == 1:
        vida_computador = vida_computador - 20
        print("Você atacou!")
    elif acao == 2:
        vida_jogador = vida_jogador + 10
        if vida_jogador > 100:
            vida_jogador = 100
        print("Você se curou!")
    elif acao == 3:
        fugiu = True
        print("Você fugiu da batalha!")
    else:
        print("Ação inválida! Você perdeu a vez.")

    # O computador só ataca se a batalha continua
    if not fugiu and vida_computador > 0:
        vida_jogador = vida_jogador - 15
        print("O computador atacou!")

print()
print("=== FIM DA BATALHA ===")

if fugiu:
    print("Você fugiu. Fim de jogo!")
elif vida_computador <= 0 and vida_jogador <= 0:
    print("Empate!")
elif vida_computador <= 0:
    print("Parabéns! " + pokemon + " venceu o Pikachu!")
else:
    print("Pikachu venceu. Você perdeu!")
