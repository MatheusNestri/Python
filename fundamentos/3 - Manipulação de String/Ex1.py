# Conte quantas vogais e consoantes existem em uma palavra 
# By Matheus Nestri Oliveira

palavra = input("Digite uma palavra: ")
vogais = "aeiouàáéíóúâêîôûãõ"
contador = 0
consoantes = 0

for letra in palavra.lower():
    if letra in vogais:
        contador += 1
    elif letra.isalpha():
        consoantes +=1

print(f"Número de vogais: {contador}")
print(f"Número de consoantes: {consoantes}")