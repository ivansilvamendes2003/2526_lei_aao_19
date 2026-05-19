def tabu_search(itens, capacidade, iteracoes=50, tabu_size=5):

    def valor(sol):
        return sum(x["valor"] for x in sol)

    # solução inicial
    sol_atual = []
    peso_atual = 0

    for item in sorted(itens, key=lambda x: x["valor"], reverse=True):
        if peso_atual + item["peso"] <= capacidade:
            sol_atual.append(item)
            peso_atual += item["peso"]

    valor_atual = valor(sol_atual)

    melhor_sol = sol_atual[:]
    melhor_valor = valor_atual

    tabu = []

    for _ in range(iteracoes):

        melhor_vizinho = None
        melhor_viz_valor = valor_atual

        for i in sol_atual:
            for j in itens:

                if j in sol_atual:
                    continue

                novo_peso = peso_atual - i["peso"] + j["peso"]

                if novo_peso > capacidade:
                    continue

                novo_valor = valor_atual - i["valor"] + j["valor"]

                if novo_valor > melhor_viz_valor:
                    melhor_viz_valor = novo_valor
                    melhor_vizinho = (i, j)

        if not melhor_vizinho:
            break

        i, j = melhor_vizinho

        sol_atual.remove(i)
        sol_atual.append(j)

        peso_atual = peso_atual - i["peso"] + j["peso"]
        valor_atual = melhor_viz_valor

        # atualizar melhor global
        if valor_atual > melhor_valor:
            melhor_sol = sol_atual[:]
            melhor_valor = valor_atual

        # tabu simples
        tabu.append((i["id"], j["id"]))
        if len(tabu) > tabu_size:
            tabu.pop(0)

    return melhor_sol, melhor_valor