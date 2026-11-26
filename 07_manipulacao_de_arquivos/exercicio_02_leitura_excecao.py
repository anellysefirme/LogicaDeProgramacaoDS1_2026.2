"""
EXERCÍCIO 02: Leitura com Tratamento de Exceção
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Tente ler o arquivo `dados_iniciais_casas_paulino.csv`.
Trate a exceção FileNotFoundError com try-except exibindo alerta amigável.
"""

# TODO: Desenvolva o algoritmo abaixo:

import csv

nome_arquivo = "dados_iniciais_casas_paulino.csv"

try:
    with open(nome_arquivo, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        dados = list(leitor)
    print(f"Arquivo '{nome_arquivo}' lido com sucesso. Total de linhas: {len(dados)}")
except FileNotFoundError:
    print(
        f"Aviso: Não foi possível encontrar o arquivo '{nome_arquivo}'. "
        "Verifique se o ficheiro está na mesma pasta do script e se o nome está correto."
    )
