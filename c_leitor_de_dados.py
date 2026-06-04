def carregar_instancia(caminho_ficheiro):

    with open(caminho_ficheiro, "r") as ficheiro_aberto:
        linhas_ficheiro = [linha.strip() for linha in ficheiro_aberto.readlines() if linha.strip()]

    if len(linhas_ficheiro) < 2:  # Se houver menos de duas linhas
        raise ValueError("Ficheiro inválido")

    numero_itens = int(linhas_ficheiro[0])

    if len(linhas_ficheiro) < numero_itens + 2:  # Se o valor das linhas não bate certo
        raise ValueError("Ficheiro inválido")

    itens = []

    for indice_linha in range(1, numero_itens + 1):
        identificador_item, valor, peso = map(int, linhas_ficheiro[indice_linha].split())

        itens.append({
            "id": identificador_item,
            "valor": valor,
            "peso": peso
        })

    capacidade_mochila = int(linhas_ficheiro[numero_itens + 1])

    return itens, capacidade_mochila