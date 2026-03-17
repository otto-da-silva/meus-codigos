import random,time,os

print("bem vindo ao jogo de adivinhação de números")

regra = input("você quer ver as regras do jogo?")
if regra == "sim":
    print("as regras são:"
    "1-o bot ira escolher um número de 1 a 10 e você tera que adivinhar"
    "2-você so pode colocar números não letras")

if regra == "não":
    print("tudo bem,aqui vai o jogo")

bot = random.randint(0, 10)

player = input("qual número você quer escolher?")
if player == bot:
    print("você ganhou 😀😀😀😀")

elif player != bot:
    print("você errou, recomece!")
    player = input("qual número você quer escolher?")