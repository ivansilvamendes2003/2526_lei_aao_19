# Importacoes de bibliotecas internas
import os
import logging

# Importacoes de bibliotecas modulares
from b_utilitarios import gerir_ficheiro
from g_execucao import executar_instancias

os.makedirs("resultados", exist_ok=True)

logging.basicConfig(
    filename="resultados/execucao.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

# =====================================================================================
# Inicio do fluxo
# =====================================================================================

diretorio_instancias = "instancias"
diretorio_resultados = "resultados"

# Solucoes otimas fornecidas no PDF

solucoes_otimas_por_instancia = {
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

resultados_das_instancias = executar_instancias(
    diretorio_instancias,
    solucoes_otimas_por_instancia
)

gerir_ficheiro(
    diretorio_resultados,
    "resultados.csv",
    resultados_das_instancias
)