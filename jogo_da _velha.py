import random

Jogo_da_velha = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

def exibir_tabuleiro():
    for i in range(3):
        print("|", Jogo_da_velha[0+i*3], "|", Jogo_da_velha[1+i*3], "|", Jogo_da_velha[2+i*3], "|")

def verificar_vitoria(jogador):
    return (
        Jogo_da_velha[0] == Jogo_da_velha[1] == Jogo_da_velha[2] == jogador or
        Jogo_da_velha[3] == Jogo_da_velha[4] == Jogo_da_velha[5] == jogador or
        Jogo_da_velha[6] == Jogo_da_velha[7] == Jogo_da_velha[8] == jogador or
        Jogo_da_velha[0] == Jogo_da_velha[3] == Jogo_da_velha[6] == jogador or
        Jogo_da_velha[1] == Jogo_da_velha[4] == Jogo_da_velha[7] == jogador or
        Jogo_da_velha[2] == Jogo_da_velha[5] == Jogo_da_velha[8] == jogador or
        Jogo_da_velha[0] == Jogo_da_velha[4] == Jogo_da_velha[8] == jogador or
        Jogo_da_velha[2] == Jogo_da_velha[4] == Jogo_da_velha[6] == jogador
    )

def verificar_empate():
    return all(pos == 'X' or pos == 'O' for pos in Jogo_da_velha)

while True:
    exibir_tabuleiro()

    # Jogador humano
    while True:
        try:
            jogador = int(input('Em qual posição você deseja colocar um X?: '))
            if jogador < 1 or jogador > 9:
                print("Digite um número de 1 a 9.")
                continue
            if Jogo_da_velha[jogador-1] in ['X', 'O']:
                print("Esse espaço já está ocupado.")
                continue
            Jogo_da_velha[jogador-1] = 'X'
            break
        except ValueError:
            print("Digite um número válido.")

    if verificar_vitoria('X'):
        exibir_tabuleiro()
        print("Você ganhou!")
        break

    if verificar_empate():
        exibir_tabuleiro()
        print("Empate!")
        break

    # Bot (jogador O)
    print("\nVez do bot...\n")
    posicoes_disponiveis = [i for i in range(9) if Jogo_da_velha[i] not in ['X', 'O']]
    if posicoes_disponiveis:
        escolha_bot = random.choice(posicoes_disponiveis)
        Jogo_da_velha[escolha_bot] = 'O'

        if verificar_vitoria('O'):
            exibir_tabuleiro()
            print("O bot venceu!")
            break

        if verificar_empate():
            exibir_tabuleiro()
            print("Empate!")
            break