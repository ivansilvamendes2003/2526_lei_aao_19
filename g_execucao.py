# Importacoes de bibliotecas internas
import os
import time

# Importacoes de bibliotecas modulares
from b_utilitarios import calcular_desvio_percentual
from c_leitor_de_dados import carregar_instancia
from d_heuristicas_construtivas import heuristica_racio_peso, heuristica_valor_absoluto
from e_heuristicas_de_melhoria import heuristica_de_melhoria_insercao, heuristica_de_melhoria_troca
from f_metaheuristica_tabu import metaheuristica_pesquisa_tabu


def obter_itens_fora_da_mochila(itens_disponiveis, itens_na_mochila):
    return [
        item for item in itens_disponiveis
        if item not in itens_na_mochila
    ]


def escolher_melhor_solucao_construtiva(
    solucao_racio,
    valor_racio,
    solucao_valor_absoluto,
    valor_valor_absoluto
):
    if valor_racio >= valor_valor_absoluto:
        return solucao_racio, valor_racio, "Rácio valor/peso"

    return solucao_valor_absoluto, valor_valor_absoluto, "Valor absoluto"


def executar_instancia(nome_instancia, caminho_instancia, solucao_otima):
    print(f"\n{'=' * 60}")
    print(f"Instancia carregada: {nome_instancia}")
    print(f"{'=' * 60}")

    itens_disponiveis, capacidade_mochila = carregar_instancia(caminho_instancia)

    # Heuristicas Construtivas

    inicio_cronometro = time.perf_counter()

    solucao_racio, valor_racio = heuristica_racio_peso(
        itens_disponiveis,
        capacidade_mochila
    )

    tempo_racio = time.perf_counter() - inicio_cronometro

    inicio_cronometro = time.perf_counter()

    solucao_valor_absoluto, valor_valor_absoluto = heuristica_valor_absoluto(
        itens_disponiveis,
        capacidade_mochila
    )

    tempo_valor_absoluto = time.perf_counter() - inicio_cronometro

    solucao_construtiva, valor_construtiva, nome_construtiva = escolher_melhor_solucao_construtiva(
        solucao_racio,
        valor_racio,
        solucao_valor_absoluto,
        valor_valor_absoluto
    )

    # Heuristicas de Melhoria Local por insercao

    itens_fora_da_mochila = obter_itens_fora_da_mochila(
        itens_disponiveis,
        solucao_construtiva
    )

    inicio_cronometro = time.perf_counter()

    solucao_insercao, valor_insercao = heuristica_de_melhoria_insercao(
        solucao_construtiva,
        itens_fora_da_mochila,
        capacidade_mochila
    )

    tempo_insercao = time.perf_counter() - inicio_cronometro

    # Heuristicas de Melhoria Local por troca

    itens_fora_da_mochila = obter_itens_fora_da_mochila(
        itens_disponiveis,
        solucao_insercao
    )

    inicio_cronometro = time.perf_counter()

    solucao_troca, valor_troca = heuristica_de_melhoria_troca(
        solucao_insercao,
        itens_fora_da_mochila,
        capacidade_mochila
    )

    tempo_troca = time.perf_counter() - inicio_cronometro

    # Metaheuristica de Pesquisa Tabu

    itens_fora_da_mochila = obter_itens_fora_da_mochila(
        itens_disponiveis,
        solucao_troca
    )

    inicio_cronometro = time.perf_counter()

    solucao_tabu, valor_tabu = metaheuristica_pesquisa_tabu(
        solucao_troca,
        itens_fora_da_mochila,
        capacidade_mochila
    )

    tempo_tabu = time.perf_counter() - inicio_cronometro

    # Métricas finais de execucao

    solucao_inicial = valor_construtiva
    solucao_encontrada = valor_tabu

    desvio_percentual = calcular_desvio_percentual(
        solucao_otima,
        solucao_encontrada
    )

    tempo_total = (
        tempo_racio
        + tempo_valor_absoluto
        + tempo_insercao
        + tempo_troca
        + tempo_tabu
    )

    print(f"Melhor construtiva: {nome_construtiva}")
    print(f"SO: {solucao_otima}")
    print(f"Valor rácio: {valor_racio}")
    print(f"Valor absoluto: {valor_valor_absoluto}")
    print(f"Após inserção: {valor_insercao}")
    print(f"Após troca: {valor_troca}")
    print(f"SE final: {solucao_encontrada}")
    print(f"Desvio: {desvio_percentual:.6f}%")
    print(f"Tempo total: {tempo_total:.4f}s")

    return [
        nome_instancia,
        solucao_otima,
        solucao_inicial,
        solucao_encontrada,
        round(desvio_percentual, 6),
        round(tempo_total, 4)
    ]


def executar_instancias(diretorio_instancias, solucoes_otimas_por_instancia):
    resultados_das_instancias = []

    ficheiros_das_instancias = sorted(os.listdir(diretorio_instancias))

    for nome_instancia in ficheiros_das_instancias:

        if not nome_instancia.endswith(".txt"):
            continue

        caminho_instancia = os.path.join(
            diretorio_instancias,
            nome_instancia
        )

        solucao_otima = solucoes_otimas_por_instancia.get(nome_instancia, 0)

        resultado_instancia = executar_instancia(
            nome_instancia,
            caminho_instancia,
            solucao_otima
        )

        resultados_das_instancias.append(resultado_instancia)

        time.sleep(0.5)

    return resultados_das_instancias