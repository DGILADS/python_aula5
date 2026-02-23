"""
Projeto: Planejamento de Rotas Inteligente
Autor: Diego Gil
Python: 3.14.3
"""

import math
import itertools
from typing import List
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt


# =============================
# PARTE 1 — PERMUTAÇÃO
# =============================

def calcular_permutacoes(num_locais: int) -> int:
    """
    Calcula o número total de permutações possíveis.
    """
    return math.factorial(num_locais)


# =============================
# PARTE 2 — MODELAGEM DE DADOS
# =============================

def criar_dataframe() -> pd.DataFrame:
    """
    Cria o DataFrame base com os dados do problema.
    """

    dados = {
        "Local": [
            "Centro Comercial", "Zona Industrial", "Parque Tecnológico",
            "Universidade", "Condomínio Residencial", "Área Hospitalar",
            "Shopping Norte", "Bairro Comercial", "Mercado Municipal",
            "Estação Rodoviária"
        ],
        "Prob_Alta_Demanda": [70, 65, 60, 45, 50, 55, 40, 50, 30, 25],
        "Distancia_km": [15, 20, 18, 10, 8, 12, 22, 5, 16, 14],
        "Dias": [
            ["Seg", "Qua", "Sex"],
            ["Ter", "Qui"],
            ["Seg", "Qua", "Sex"],
            ["Seg", "Ter", "Qua", "Qui", "Sex"],
            ["Ter", "Qui"],
            ["Seg", "Ter", "Qua", "Qui", "Sex"],
            ["Seg", "Qua", "Sex"],
            ["Seg", "Ter", "Qua", "Qui", "Sex"],
            ["Ter", "Qui", "Sab"],
            ["Seg", "Ter", "Qua", "Qui", "Sex"]
        ]
    }

    return pd.DataFrame(dados)


# =============================
# SCORE DE PRIORIDADE
# =============================

def calcular_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Score baseado em:
    - Alta demanda
    - Penalização por distância

    Fórmula:
    score = probabilidade / distância
    """

    df["Score"] = df["Prob_Alta_Demanda"] / df["Distancia_km"]

    return df


# =============================
# FILTRAR POR DIA
# =============================

def filtrar_por_dia(df: pd.DataFrame, dia: str) -> pd.DataFrame:
    """
    Retorna locais disponíveis em determinado dia.
    """

    return df[df["Dias"].apply(lambda x: dia in x)]


# =============================
# GERAR COMBINAÇÕES
# =============================

def gerar_combinacoes(df: pd.DataFrame, tamanho: int = 3):
    """
    Gera combinações possíveis de visitas para um dia.
    """

    locais = df["Local"].tolist()

    return list(itertools.combinations(locais, tamanho))


# =============================
# NETWORKX
# =============================

def gerar_grafo(locais: List[str]) -> None:
    """
    Gera grafo simples representando rota.
    """

    G = nx.DiGraph()

    deposito = "Depósito"
    G.add_node(deposito)

    for local in locais:
        G.add_edge(deposito, local)

    pos = nx.spring_layout(G)

    nx.draw(G, pos, with_labels=True, node_size=3000)
    plt.title("Representação Simplificada da Rota")
    plt.show()


# =============================
# MAIN
# =============================

def main() -> None:

    print("===== PARTE 1 =====")
    permutacoes = calcular_permutacoes(5)
    print(f"Total de rotas possíveis: {permutacoes}")

    print("\n===== PARTE 2 =====")

    df = criar_dataframe()
    df = calcular_score(df)

    print("\nTop prioridades gerais:")
    print(df.sort_values("Score", ascending=False).head())

    dia = "Seg"

    print(f"\nLocais disponíveis na {dia}:")
    df_dia = filtrar_por_dia(df, dia)
    print(df_dia[["Local", "Score"]])

    combinacoes = gerar_combinacoes(df_dia, tamanho=3)

    print("\nCombinações possíveis (3 locais):")
    print(combinacoes[:5])

    print("\nGerando grafo exemplo...")
    gerar_grafo(df_dia["Local"].tolist())


if __name__ == "__main__":
    main()
