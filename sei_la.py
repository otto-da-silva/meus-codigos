import time

cabeça = ['😎', '🤩', '😮']
corpo = ['🧥', '👗', '👔',]  
pes = ['👞👞', '🩰', '🧦']

pergunta1 = input('escolha entre 1, 2, 3 para a cabeça: ')
time.sleep(1)
pergunta2 = input('escolha entre 1, 2, 3, para o corpo: ')
time.sleep(1)
pergunta3 = input('escolha entre 1, 2, 3 para os pés: ')

if pergunta1 == '1':
    print(cabeça[0])

if pergunta1 == '2':
    print(cabeça[1])

if pergunta1 == '3':
    print(cabeça[2])

if pergunta2 == '1':
    print(corpo[0])


if pergunta2 == '2':
    print(corpo[1])

if pergunta2 == '3':
    print(corpo[2])

if pergunta3 == '1':
    print(pes[0])

if pergunta3 == '2':
    print(pes[1])

if pergunta3 == '3':
 print(pes[2])