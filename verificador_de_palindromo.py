import unicodedata
import string

def limpar_texto(texto):
    texto = unicodedata.normalize('NFD', texto)
    texto = texto.encode('ascii', 'ignore').decode('utf-8')
    
    texto = texto.lower()
    texto = ''.join(c for c in texto if c not in string.punctuation and c != ' ')
    
    return texto

def eh_palindromo(texto):
    texto_limpo = limpar_texto(texto)
    return texto_limpo == texto_limpo[::-1]

entrada = input("Digite uma palavra ou frase: ")

if eh_palindromo(entrada):
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")