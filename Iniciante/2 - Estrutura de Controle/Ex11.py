# Crie um script que receba um número e exiba se ele é "Positivo", "Negativo" ou "Zero"
# By Matheus Nestri Oliveira

print("Seu número é:")
print("Positivo, Negativo ou Zero")
numero = float(input("Digite um numero:"))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Zero")