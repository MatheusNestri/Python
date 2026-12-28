# Gerador de Senhas
# By Matheus Nestri Oliveira

import secrets
import string


def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = "".join(secrets.choice(caracteres) for _ in range(tamanho))
    return senha

tamanho_desejado = int(input("Digite o tamanho da senha que deseja criar: "))
senha_gerada = gerar_senha(tamanho_desejado)

print("\nSua Senha Segura")
print(f"Senha: {senha_gerada}")