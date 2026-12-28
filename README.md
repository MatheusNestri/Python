# Python para Segurança da Informação

Meus estudos de Python, dos fundamentos a ferramentas simples de segurança.

*My Python studies, from the basics to simple security tools.*

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [`fundamentos`](fundamentos) | Exercícios de sintaxe, estruturas de controle, strings e listas, além de uma calculadora e um jokenpô |
| [`seguranca`](seguranca) | Scripts voltados à segurança |

## Projetos de segurança

- [`gerador_de_senhas.py`](seguranca/gerador_de_senhas.py): gera senhas com o módulo `secrets`, próprio para dados sensíveis. O módulo `random` é previsível e não deve ser usado para senhas.

## Como executar

Requer Python 3.6 ou superior, sem instalar nada além dele.

```bash
python seguranca/gerador_de_senhas.py
```
