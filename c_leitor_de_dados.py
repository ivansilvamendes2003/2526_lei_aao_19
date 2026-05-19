def carregar_instancia (filepath):

    with open(filepath, "r") as f:
        linhas = [l.strip() for l in f.readlines() if l.strip()]

    if len(linhas) < 2: #Se houver menos de duas linhas
        raise ValueError("Ficheiro inválido")

    n = int(linhas[0])

    if len(linhas) < n + 2: #Se o valor das linhas não bate certo
        raise ValueError("Ficheiro inválido")

    itens = []

    for i in range(1, n + 1):
        item_id, valor, peso = map(int, linhas[i].split())

        itens.append({
            "id": item_id,
            "valor": valor,
            "peso": peso
        })

    capacidade = int(linhas[n + 1])

    return itens, capacidade