import random

nomes = [
    'alberto','cr7 siuuuuuu','sthepen curry','👍',
    'sua avó','josicleiton','ENTEROGERMINAAAHHHHHHH',
    'AHHHHHHHHHHHHHH','guilherme'
]

dolares = 500

print('🎰 BEM VINDO AO JOGO É OS GURI DA BET 😎')

while True:
    if dolares <= 0:
        print('💀 Você ficou sem dólares! Game Over.')
        break

    print('\nVocê tem', dolares, 'dólares')
    escolha = input('Digite "jogar" para apostar ou "sair" para encerrar: ').lower()

    if escolha == 'sair':
        print('👋 Valeu por jogar! Saldo final:', dolares)
        break

    if escolha != 'jogar':
        print('Opção inválida!')
        continue

    bot_nome = random.choice(nomes)
    aposta_bot = random.randint(300, 450)

    try:
        aposta_user = int(input('Quanto você quer apostar?: '))
        if aposta_user <= 0 or aposta_user > dolares:
            print('Aposta inválida!')
            continue
    except ValueError:
        print('Digite um número válido!')
        continue

    try:
        escolha_user = int(input('Escolha um número (1, 2 ou 3): '))
        if escolha_user not in [1, 2, 3]:
            print('Número inválido!')
            continue
    except ValueError:
        print('Digite um número válido!')
        continue

    escolha_bot = random.randint(1, 3)
    dado = random.randint(1, 3)

    print('\n🤖 Bot:', bot_nome)
    print('🎲 NÚMERO SORTEADO:', dado)
    print('Número do bot:', escolha_bot)

    if dado == escolha_user and dado != escolha_bot:
        dolares += aposta_bot
        print(f'🔥 VOCÊ GANHOU! +{aposta_bot} dólares')

    elif dado == escolha_bot and dado != escolha_user:
        dolares -= aposta_user
        print(f'💀 VOCÊ PERDEU! -{aposta_user} dólares')

    else:
        print('😐 Ninguém ganhou nessa rodada')

print('🎯 Fim do jogo')
