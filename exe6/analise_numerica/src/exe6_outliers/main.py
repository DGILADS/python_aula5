"""
Módulo de execução para teste de detecção de outliers.

Este script gera um conjunto de dados bidimensional sintético,
insere manualmente pontos extremos (outliers artificiais) e
aplica dois métodos de detecção:

- IQR (Interquartile Range)
- DBSCAN (Density-Based Spatial Clustering of Applications with Noise)

Objetivo:
Comparar o comportamento de um método estatístico robusto
(IQR) com um método baseado em densidade (DBSCAN).
"""

import numpy as np
from exe6_outliers.outliers import (
    detectar_outliers_iqr,
    detectar_outliers_dbscan
)


def main() -> None:
    """
    Função principal para execução do experimento.

    Etapas:
    1. Geração de dados normais bidimensionais.
    2. Inserção manual de outliers extremos.
    3. Aplicação dos métodos IQR e DBSCAN.
    4. Exibição do número de outliers detectados.
    """

    # Fixação da semente para reprodutibilidade dos resultados
    np.random.seed(42)

    # --------------------------------------------------------
    # 1. Geração de dados normais (distribuição gaussiana)
    # --------------------------------------------------------
    # 100 amostras, 2 variáveis (dados bidimensionais)
    dados_normais: np.ndarray = np.random.normal(
        loc=0.0,      # média
        scale=1.0,    # desvio padrão
        size=(100, 2)
    )

    # --------------------------------------------------------
    # 2. Inserção de outliers artificiais
    # --------------------------------------------------------
    # Pontos propositalmente distantes do centro da distribuição
    outliers: np.ndarray = np.array([
        [8, 8],
        [9, -9],
        [-10, 10]
    ])

    # Combinação dos dados normais com os outliers
    dados: np.ndarray = np.vstack([dados_normais, outliers])

    print("Total de pontos:", len(dados))

    # --------------------------------------------------------
    # 3. Aplicação do método IQR
    # --------------------------------------------------------
    out_iqr: np.ndarray = detectar_outliers_iqr(dados)

    print("Outliers detectados (IQR):", np.sum(out_iqr))

    # --------------------------------------------------------
    # 4. Aplicação do método DBSCAN
    # --------------------------------------------------------
    out_dbscan: np.ndarray = detectar_outliers_dbscan(dados)

    print("Outliers detectados (DBSCAN):", np.sum(out_dbscan))


# Ponto de entrada do script
if __name__ == "__main__":
    main()
