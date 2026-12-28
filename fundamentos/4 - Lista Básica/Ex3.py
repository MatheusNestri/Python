# Ordene 3 números em ordem crescente
# By Matheus Nestri Oliveira

print("Digite 3 números:")

numeros = []

for i in range(3):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)
    
numeros.sort()

print("\nResultado:")
print(f"Números em ordem crescente: {numeros}")