# Conte quantas vogais e consoantes existem em uma palavra 
# By Matheus Nestri Oliveira

palavra = input("Digite uma palavra: ")
vogais = "aeiouáéíóúâêîôûãõ"
contador = 0
consoantes = 0

for letra in palavra.lower():
    if letra in vogais:
        contador += 1
    else:
        consoantes +=1

print(f"Número de vogais: {contador}")
print(f"Número de consoantes: {consoantes}")