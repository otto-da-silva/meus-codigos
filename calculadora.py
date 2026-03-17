import time

print("bem vindo a calculadora")
n1 = int(input("qual será o primeiro número?: "))
op = input("e qual sera a operação?: ")
n2 = int(input("e por último, qual será o segundo número?: "))

if op == "+":
    print(n1 + n2)

elif op == "-":
    print(n1 - n2)

elif op == "*":
    print(n1 * n2)

elif op == "÷":
    print(n1 / n2)

else:
    print("algo deu errado .... 💥💥💥💥💥💥💥💀")
