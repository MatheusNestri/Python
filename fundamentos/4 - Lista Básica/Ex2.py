# Crie uma nova lista contendo apenas os números pares de uma lista dada.
# By Matheus Nestri Oliveira

quantidade = int(input("Qual tamanho da lista em números: "))

numeros = []
pares = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)
    if num % 2 == 0:
        pares.append(num)
        
print("\nResultados:")
print(f"Lista digitada: {numeros}")
print("")
print(f"Nova Lista - Pares")
print(f"Lista: {pares}")