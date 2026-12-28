# Pedra, Papel e Tesoura (Jokenpo)
# By Matheus Nestri Oliveira

import random

opcoes = ["pedra", "papel", "tesoura"]

jogador = input("Escolha Pedra, Papel ou Tesoura: ").strip().lower()
if jogador not in opcoes:
    print("Inválido, digite novamente")
    jogador = input("Escolha Pedra, Papel ou Tesoura: ").strip().lower()

computador = random.choice(opcoes)

print(f"\nVocê escolheu: {jogador.capitalize()}")
print(f"O computador escolheu: {computador.capitalize()}\n") 

if jogador == computador:
    print("EMPATE!")
elif (
    (jogador == "pedra" and computador == "tesoura")
    or (jogador == "papel" and computador == "pedra")
    or (jogador == "tesoura" and computador == "papel")
):
    print("VOCÊ VENCEU!")
else:
    print("O COMPUTADOR VENCEU!")