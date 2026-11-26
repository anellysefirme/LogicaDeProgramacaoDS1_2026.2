"""
EXERCÍCIO 05: Consolidador de Notas em Arquivo
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia a nota final de 5 alunos, armazene em uma lista e, ao final,
salve cada nota em uma nova linha do arquivo `notas_finais_2026.txt`.
"""

# TODO: Desenvolva o algoritmo abaixo:
notas = []

for i in range(1, 6):
    nota = float(input(f"Digite a nota final do aluno {i}: "))
    notas.append(nota)

with open("notas_finais_2026.txt", "w", encoding="utf-8") as arquivo:
    for nota in notas:
        arquivo.write(f"{nota}\n")

print("Notas salvas com sucesso em notas_finais_2026.txt!")
