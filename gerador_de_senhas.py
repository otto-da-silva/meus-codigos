import time
import random
import string

caracteres = string.ascii_letters + string.digits
senha = ''

print('BEM VINDO AO GERADOR DE SENHAS')

tamanho = int(input('Qual será o tamanho da senha?: '))
opcao = input('Digite Y para gerar a senha ou N para parar: ')

if opcao.lower() == 'y':
    print('ok...')
    
    time.sleep(random.randint(1, 3))
    print('senha sendo gerada...')
    
    time.sleep(random.randint(1, 3))
    print('senha sendo gerada...')
    
    time.sleep(random.randint(1, 3))
    print('senha sendo gerada...')

    for _ in range(tamanho):
        senha += random.choice(caracteres)

    print('Sua senha é:', senha)
else:
    print('Operação cancelada.')