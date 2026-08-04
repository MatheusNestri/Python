# Crie um programa que verifique se um número é maior que 10 e menor que 20
# By Matheus Nestri Oliveira

numero = float(input("Digite um numero:"))

if numero == 10:
    print("Seu número é 10")
elif 10 < numero < 20:
    print("Seu número é maior que 10 e menor que 20")
elif numero == 20:
    print("Seu número é 20")
elif numero > 20:
    print("Seu número é maior que 20")
else:
    print("Menor que 10")