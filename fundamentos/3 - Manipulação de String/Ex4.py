# Conte quantas palavras e letras existem em uma frase
# By Matheus Nestri Oliveira

frase = input("Digite uma frase: ")
vogais = "aeiouàáéíóúâêîôûãõ"
contador = 0
consoantes = 0
total = 0

for letra in frase.lower():
    if letra in vogais:
        contador += 1
    elif letra.isalpha():
        consoantes +=1

total = contador + consoantes 

palavras1 = frase.split()
quantidade_palavras = len(palavras1)

print(f"Número de vogais: {contador}")
print(f"Número de consoantes: {consoantes}")
print(f"Sua frase tem: {quantidade_palavras} palavra(s) e {total} letras")