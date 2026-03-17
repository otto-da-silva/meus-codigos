import time
import winsound

tempo = int(input("Digite o tempo em segundos: "))

for i in range(tempo, 0, -1):
    print(i)
    time.sleep(1)

print("⏰ Tempo esgotado!")
winsound.Beep(1000, 5000)