# Cheque se uma palavra é idêntica quando lida ao contrário
# By Matheus Nestri Oliveira

palavra = input("Digite uma frase: ")
palavra_invertida = palavra[::-1]

if palavra_invertida == palavra:
    print(f"Sua palavra é um palíndromo")
else:
    print(f"Sua palavra não é um palíndromo")