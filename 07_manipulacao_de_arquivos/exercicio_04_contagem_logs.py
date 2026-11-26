"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

# TODO: Desenvolva o algoritmo abaixo:
from collections import Counter
import re


def gerar_relatorio_falhas(caminho_arquivo: str, palavras_chave: list[str]) -> None:
    # Normaliza as palavras-chave para minúsculas
    alvos = [palavra.lower() for palavra in palavras_chave]
    contagem = Counter({palavra: 0 for palavra in alvos})

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                # Extrai palavras ignorando pontuação
                palavras_linha = re.findall(r"\b\w+\b", linha.lower())
                for palavra in palavras_linha:
                    if palavra in contagem:
                        contagem[palavra] += 1
    except FileNotFoundError:
        print(f"Erro: arquivo '{caminho_arquivo}' não encontrado.")
        return

    total_falhas = sum(contagem.values())

    print("=== RELATÓRIO CONSOLIDADO DE FALHAS ===")
    for palavra, qtd in contagem.most_common():
        print(f"{palavra.upper():<12}: {qtd}")
    print("-" * 38)
    print(f"Total de ocorrências: {total_falhas}")


if __name__ == "__main__":
    arquivo_log = "app.log"
    keywords = ["error", "fail", "exception", "timeout", "critical"]
    gerar_relatorio_falhas(arquivo_log, keywords)
