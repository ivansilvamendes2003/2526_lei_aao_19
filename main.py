import os
import time
import csv

from loader import carregar_instancia
from greedy_ratio import greedy_knapsack
from greedy_value import greedy_value
from tabu_search import tabu_search


PASTA = "instances"
resultados = []

ficheiros = sorted(os.listdir(PASTA))


for ficheiro in ficheiros:

    if not ficheiro.endswith(".txt"):
        continue

    caminho = os.path.join(PASTA, ficheiro)

    print("\n" + "=" * 60)
    print(f"INSTÂNCIA: {ficheiro}")
    print("=" * 60)

    # -----------------------
    # CARREGAR INSTÂNCIA
    # -----------------------
    itens, capacidade = carregar_instancia(caminho)

    # -----------------------
    # GREEDY RATIO (SI base)
    # -----------------------
    inicio = time.perf_counter()
    _, greedy_ratio = greedy_knapsack(itens, capacidade)
    tempo_ratio = time.perf_counter() - inicio

    # -----------------------
    # GREEDY VALUE
    # -----------------------
    inicio = time.perf_counter()
    _, greedy_value_res = greedy_value(itens, capacidade)
    tempo_value = time.perf_counter() - inicio

    # -----------------------
    # TABU SEARCH (SE)
    # -----------------------
    inicio = time.perf_counter()
    _, tabu_res = tabu_search(itens, capacidade)
    tempo_tabu = time.perf_counter() - inicio

    # -----------------------
    # OUTPUT LIMPO
    # -----------------------
    print(f"Guloso Razão: {greedy_ratio}")
    print(f"Guloso Valor: {greedy_value_res}")
    print(f"Tabu Search: {tabu_res}")

    # -----------------------
    # GUARDAR RESULTADOS
    # -----------------------
    resultados.append([
        ficheiro,
        greedy_ratio,
        tempo_ratio,
        greedy_value_res,
        tempo_value,
        tabu_res,
        tempo_tabu
    ])

    time.sleep(1)


# -----------------------
# EXPORTAR CSV
# -----------------------
with open("resultados.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Instancia",
        "Greedy_Ratio",
        "Tempo_Ratio",
        "Greedy_Value",
        "Tempo_Value",
        "Tabu",
        "Tempo_Tabu"
    ])

    writer.writerows(resultados)

print("\nResultados exportados para resultados.csv")