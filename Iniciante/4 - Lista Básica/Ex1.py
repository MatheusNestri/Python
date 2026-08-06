# Encontre o maior e o menor valor em uma lista
# By Matheus Nestri Oliveira

quantidade = int(input("Qual tamanho da lista em números: "))

numeros = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

maior = max(numeros)
menor = min(numeros)

print("\nResultados:")
print(f"Lista digitada: {numeros}")
print(f"O MAIOR valor é: {maior}")
print(f"O MENOR valor é: {menor}")