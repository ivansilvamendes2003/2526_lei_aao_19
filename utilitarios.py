def exibir(itens_escolhidos, valor_total):
    print("-" * 40)
    print("Itens na Mochila:")

    for item in itens_escolhidos:
        print(
            f"{item['nome']} | Valor: {item['valor']} | Peso: {item['peso']}"
        )

    print("-" * 40)
    print(f"Valor Total Acumulado: {valor_total}")