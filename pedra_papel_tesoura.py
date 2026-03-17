import time
import random

pj = 0  # Pontuação do jogador
pc = 0  # Pontuação do computador

while True:
    jogador = input("Escolha pedra, papel ou tesoura: ")
    if jogador == "pedra" or jogador == "papel" or jogador == "tesoura":
        computador = random.randint(1, 3)
        if computador == 1:
            computador = "pedra"
        elif computador == 2:
            computador = "tesoura"
        elif computador == 3:
            computador = "papel"

        time.sleep(1)
        print('pedra')
        time.sleep(1)
        print('papel')
        time.sleep(1)
        print('tesoura!!!')
        print("O computador escolheu:", computador)

        if computador == jogador:
            print("Empate!")
        elif jogador == "pedra" and computador == "tesoura":
            pj += 1
            print("Você venceu!")
        elif jogador == "papel" and computador == "pedra":
            pj += 1
            print("Você venceu!")
        elif jogador == "tesoura" and computador == "papel":
            pj += 1
            print("Você venceu!")
        else:
            print("Você perdeu!")
            pc += 1

        print("Pontuação do jogador:", pj, "Pontuação do computador:", pc)
    else:
        print("Opção inválida")