"""
Módulo de execução para geração de visualizações estatísticas.

Este script demonstra a integração entre NumPy e Matplotlib
para criação de visualizações informativas a partir de dados
sintéticos bidimensionais.

Visualizações geradas:
- Gráfico de dispersão (Scatter Plot)
- Histograma das variáveis
- Mapa de calor da matriz de correlação

Objetivo:
Explorar visualmente a distribuição e a relação entre variáveis
em um conjunto de dados numéricos.
"""

import numpy as np
from exe7_visualizacao.visualizacao import (
    plot_dispersao,
    plot_histograma,
    plot_heatmap
)


def main() -> None:
    """
    Função principal para execução do experimento de visualização.

    Etapas:
    1. Fixação de semente para reprodutibilidade.
    2. Geração de dados sintéticos bidimensionais.
    3. Criação de diferentes tipos de gráficos.
    """

    # --------------------------------------------------------
    # 1. Reprodutibilidade
    # --------------------------------------------------------
    # Define uma semente fixa para garantir que os resultados
    # sejam consistentes entre diferentes execuções.
    np.random.seed(42)

    # --------------------------------------------------------
    # 2. Geração de dados sintéticos
    # --------------------------------------------------------
    # Cria 500 amostras com 2 variáveis aleatórias
    # distribuídas segundo uma normal padrão.
    dados: np.ndarray = np.random.normal(
        loc=0.0,     # média
        scale=1.0,   # desvio padrão
        size=(500, 2)
    )

    # --------------------------------------------------------
    # 3. Geração das visualizações
    # --------------------------------------------------------

    # Gráfico de dispersão para observar relação entre variáveis
    plot_dispersao(dados)

    # Histograma para analisar distribuição dos valores
    plot_histograma(dados)

    # Mapa de calor baseado na matriz de correlação
    plot_heatmap(dados)


# Ponto de entrada do script
if __name__ == "__main__":
    main()
