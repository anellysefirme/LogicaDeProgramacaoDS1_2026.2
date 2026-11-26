"""
EXERCÍCIO 05: Matriz Bidimensional Escolar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma matriz com 3 alunos [nome, nota1, nota2].
Percorra a matriz, calcule a média de cada um e exiba:
"Aluno: [Nome] | Média: [Média] | Situação: [Aprovado / Prova Final]"
(Critério: Média >= 6.0 aprovado).
"""

# TODO: Desenvolva o algoritmo abaixo:
"""
EXERCÍCIO 05: Matriz Bidimensional Escolar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma matriz com 3 alunos [nome, nota1, nota2].
Percorra a matriz, calcule a média de cada um e exiba:
"Aluno: [Nome] | Média: [Média] | Situação: [Aprovado / Prova Final]"
(Critério: Média >= 6.0 aprovado).
"""

# Criando a matriz com 3 alunos
alunos = [
    ["Ana", 8.0, 7.0],
    ["João", 5.0, 6.0],
    ["Maria", 4.0, 5.0]
]

# Percorrendo a matriz
for aluno in alunos:
    nome = aluno[0]
    nota1 = aluno[1]
    nota2 = aluno[2]

    # Calculando a média
    media = (nota1 + nota2) / 2

    # Verificando a situação do aluno
    if media >= 6.0:
        situacao = "Aprovado"
    else:
        situacao = "Prova Final"

    # Exibindo os resultados
    print(f"Aluno: {nome} | Média: {media:.1f} | Situação: {situacao}")