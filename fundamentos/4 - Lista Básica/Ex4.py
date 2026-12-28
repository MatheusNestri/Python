# Receba uma lista com elementos repetidos e retorne uma sem duplicatas
# By Matheus Nestri Oliveira

quantidade = int(input("Qual tamanho da lista em números: "))

numeros = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    if num not in numeros:
        numeros.append(num)
        
print("\nResultados:")
print("Sem números repetidos")
print(f"Lista digitada: {numeros}")