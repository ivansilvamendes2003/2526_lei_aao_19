import random

def tabu_search(itens, capacidade, iteracoes=50, tabu_size=5):

    sol_atual = []
    peso = 0

    # solução inicial greedy manual (evita dependência)
    for item in sorted(itens, key=lambda x: x["valor"], reverse=True):
        if peso + item["peso"] <= capacidade:
            sol_atual.append(item)
            peso += item["peso"]

    def valor(sol):
        return sum(x["valor"] for x in sol)

    melhor_sol = sol_atual[:]
    melhor_valor = valor(sol_atual)

    tabu = []

    for _ in range(iteracoes):

        vizinhos = []

        # gerar vizinhos por swap
        for i in sol_atual:
            for j in itens:
                if j in sol_atual:
                    continue

                nova = sol_atual.copy()
                nova.remove(i)
                nova.append(j)

                if sum(x["peso"] for x in nova) <= capacidade:
                    if nova not in tabu:
                        vizinhos.append(nova)

        if not vizinhos:
            break

        # escolher melhor vizinho
        sol_atual = max(vizinhos, key=valor)

        tabu.append(sol_atual)
        if len(tabu) > tabu_size:
            tabu.pop(0)

        if valor(sol_atual) > melhor_valor:
            melhor_sol = sol_atual[:]
            melhor_valor = valor(sol_atual)

    return melhor_sol, melhor_valor