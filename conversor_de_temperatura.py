try:
    celsius = float(input("Digite a temperatura em Celsius: "))
    
    fahrenheit = (celsius * 9/5) + 32

    print(f"{celsius}°C equivalem a {fahrenheit:.2f}°F")

except ValueError:
    print("Erro: você deve digitar um número válido, como 25 ou 36.6")
