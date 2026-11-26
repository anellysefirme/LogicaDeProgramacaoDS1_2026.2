"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

# TODO: Desenvolva o algoritmo abaixo:

def registrar_acessos():
    turmas = []

    for i in range(1, 4):
        print(f"--- Turma {i} ---")
        nome_turma = input("Nome ou código da turma: ").strip()
        entrada = input("Horário de entrada (ex.: 08:00): ").strip()
        saida = input("Horário de saída (ex.: 10:00): ").strip()
        turmas.append((nome_turma, entrada, saida))

    with open("acessos_laboratorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("REGISTRO DE ACESSOS DO LABORATÓRIO\n")
        arquivo.write("-" * 40 + "\n")
        for nome_turma, entrada, saida in turmas:
            arquivo.write(
                f"Turma: {nome_turma} | Entrada: {entrada} | Saída: {saida}\n"
            )

    print("\nDados salvos com sucesso em 'acessos_laboratorio.txt'.")


if __name__ == "__main__":
    registrar_acessos()

