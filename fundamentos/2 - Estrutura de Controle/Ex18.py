# Crie um exemplo de laço while True que só termina quando o usuário digitar a palavra "sair"
# By Matheus Nestri Oliveira

while True:
    entrada = input("Digite algo (ou 'sair' para encerrar): ")
    if entrada.lower() == "sair":
        break