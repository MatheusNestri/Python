# Escreva uma função que receba uma lista e retorne o produto de seus elementos
# By Matheus Nestri Oliveira

def calcular_produto(lista):
    produto = 1
    for num in lista:
        produto *= num  
    return produto

quantidade = int(input("Qual tamanho da lista em números: "))

numeros = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)
    
resultado = calcular_produto(numeros)

print("\nResultado:")
print(f"Lista digitada: {numeros}")
print(f"O produto de todos os elementos é: {resultado}")