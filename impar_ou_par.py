import time,os,random

print("seja bem vindo ao impar ou par")

escolha1 = input("escolha entre impar ou par: ")
escolha2 = int(input("e qual será o número escolhido(1, 9)?: "))
bot = random.randint(1, 9)
soma = bot + escolha2

resultado = "par" if soma % 2 == 0 else "impar"

if escolha1 == resultado:
    print("Você ganhou 😁 o bot escolheu:", bot)
    print("a soma deu:", soma)
else:
    print("Você perdeu 😢 o bot escolheu:", bot)
    print("a soma deu:",soma)