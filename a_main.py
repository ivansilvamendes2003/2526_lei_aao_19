# Importacoes de bibliotecas internas

import os
import time
import csv

# Importacoes de bibliotecas modulares

from c_leitor_de_dados import carregar_instancia
from d_heuristicas_construtivas import heuristica_racio_peso
from f_metaheuristica_tabu import metaheuristica_pesquisa_tabu


# Criacao de Ferramentas para instancias

def verifica_diretorio(diretorio):
    os.makedirs(diretorio, exist_ok=True)


def tem_dados(nome_ficheiro):
    return os.path.exists(nome_ficheiro) and os.path.getsize(nome_ficheiro) > 0


def ver_ficheiro(nome_ficheiro):
    with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
        linhas = ficheiro.readlines()

    for i, linha in enumerate(linhas):
        print(linha.strip())

        if i < len(linhas) - 1:
            comando = input("ENTER para continuar | Q para sair: ").upper()

            if comando == "Q":
                print("A sair da visualização...")
                break


def gerar_nome_versionado(nome_ficheiro):

    if not os.path.exists(nome_ficheiro):
        return nome_ficheiro

    base, ext = os.path.splitext(nome_ficheiro)

    i = 1

    while os.path.exists(f"{base}_{i}{ext}"):
        i += 1

    return f"{base}_{i}{ext}"


def gravar_dados(nome_ficheiro, resultados_obtidos, tentativas=3):

    cabecalho = [
        "Instancia",
        "SO",
        "SI",
        "SE",
        "% Desvio",
        "Tempo"
    ]

    for tentativa in range(tentativas):

        try:
            with open(nome_ficheiro, "w", newline="", encoding="utf-8") as ficheiro:

                writer = csv.writer(ficheiro)

                writer.writerow(cabecalho)
                writer.writerows(resultados_obtidos)

            if tem_dados(nome_ficheiro):
                print(f"Ficheiro gravado com sucesso: {nome_ficheiro}")
                return True

        except Exception:
            print(f"Erro ao gravar (tentativa {tentativa + 1})")
            time.sleep(0.5)

    print("Falhou gravação após várias tentativas.")
    return False


def gerir_ficheiro(diretorio, nome_base, resultados_obtidos):

    verifica_diretorio(diretorio)

    nome_ficheiro = os.path.join(diretorio, nome_base)

    if not tem_dados(nome_ficheiro):
        gravar_dados(nome_ficheiro, resultados_obtidos)
        return

    print("\nFicheiro já existe com dados")
    print("A - Sobrescrever")
    print("B - Ver ficheiro")
    print("C - Criar nova versão")

    escolha = input("Escolha: ").upper()

    if escolha == "A":
        gravar_dados(nome_ficheiro, resultados_obtidos)

    elif escolha == "B":
        ver_ficheiro(nome_ficheiro)

    elif escolha == "C":
        novo_nome = gerar_nome_versionado(nome_ficheiro)
        gravar_dados(novo_nome, resultados_obtidos)

    else:
        print("Opção inválida.")


# =====================================================================================
# Inicio do fluxo
# =====================================================================================

# Definicao de importacao de dados inicial

diretorio_de_instancias = "instancias"
diretorio_de_resultados = "resultados"

resultados_obtidos = []

# Solucoes otimas fornecidas no PDF

solucoes_otimas = {
    "n_1000_1.txt": 9999946233,
    "n_1000_2.txt": 9999964987,
    "n_1000_3.txt": 9999229281,
    "n_1000_4.txt": 9999239905,
    "n_1000_5.txt": 9999251796,
    "n_1000_6.txt": 9996100344,
    "n_1000_7.txt": 9996105266,
    "n_1000_8.txt": 9996111502,
    "n_1000_9.txt": 9980488131,
    "n_1000_10.txt": 9980507700
}

lista_de_dados_de_instancias = sorted(os.listdir(diretorio_de_instancias))

for ficheiro in lista_de_dados_de_instancias:

    if not ficheiro.endswith(".txt"):
        continue

    caminho_de_ficheiro = os.path.join(
        diretorio_de_instancias,
        ficheiro
    )

    # Carregamento de ficheiros de dados

    print(f"\n{'=' * 60}")
    print(f"Instancia carregada: {ficheiro}")
    print(f"{'=' * 60}")

    valor_importado = carregar_instancia(caminho_de_ficheiro)

    elementos = valor_importado[0]
    capacidade_da_mochila = valor_importado[1]

    # Heuristica Construtiva - Gulosa por racio

    tempo_inicio = time.perf_counter()

    mochila_racio_peso, racio_peso = heuristica_racio_peso(
        elementos,
        capacidade_da_mochila
    )

    tempo_racio_peso = time.perf_counter() - tempo_inicio

    # Elementos fora da mochila

    elementos_fora_da_mochila = [
        e for e in elementos
        if e not in mochila_racio_peso
    ]

    # Heuristica de Pesquisa Tabu

    tempo_inicio = time.perf_counter()

    mochila_tabu, melhoria_tabu = metaheuristica_pesquisa_tabu(
        mochila_racio_peso,
        elementos_fora_da_mochila,
        capacidade_da_mochila
    )

    tempo_pesquisa_tabu = time.perf_counter() - tempo_inicio

    # Obter solucao otima

    so = solucoes_otimas.get(ficheiro, 0)

    # Solucao inicial

    si = racio_peso

    # Solucao encontrada

    se = melhoria_tabu

    # Calculo de desvio percentual

    if so != 0:
        desvio = ((so - se) / so) * 100
    else:
        desvio = 0

    # Exportacao de resultados

    print(f"SO: {so}")
    print(f"SI: {si}")
    print(f"SE: {se}")
    print(f"Desvio: {desvio:.6f}%")
    print(f"Tempo: {tempo_pesquisa_tabu:.4f}s")

    # Armazenamento de resultados

    resultados_obtidos.append([
        ficheiro,
        so,
        si,
        se,
        round(desvio, 6),
        round(tempo_pesquisa_tabu, 4)
    ])

    time.sleep(0.5)

# Exportacao de resultados

gerir_ficheiro(
    diretorio_de_resultados,
    "resultados.csv",
    resultados_obtidos
)