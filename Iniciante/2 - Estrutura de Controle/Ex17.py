# Escreva um laço de 1 a 10 que pule (continue) a impressão dos números pares
# By Matheus Nestri Oliveira

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)