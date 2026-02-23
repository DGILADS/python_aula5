"""
Módulo para criação de visualizações de dados utilizando
NumPy e Matplotlib.

Inclui:
- Gráfico de dispersão
- Histograma
- Mapa de calor (heatmap)
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_dispersao(dados: np.ndarray) -> None:
    """
    Cria um gráfico de dispersão 2D.

    Args:
        dados (np.ndarray): Matriz (n_amostras, 2).
    """

    if dados.shape[1] != 2:
        raise ValueError("O gráfico de dispersão requer dados 2D.")

    plt.figure()
    plt.scatter(dados[:, 0], dados[:, 1])
    plt.title("Gráfico de Dispersão")
    plt.xlabel("Variável 1")
    plt.ylabel("Variável 2")
    plt.grid(True)
    plt.show()


def plot_histograma(dados: np.ndarray) -> None:
    """
    Cria histogramas para cada variável.

    Args:
        dados (np.ndarray): Matriz (n_amostras, n_variaveis).
    """

    plt.figure()
    plt.hist(dados, bins=30)
    plt.title("Histograma das Variáveis")
    plt.xlabel("Valores")
    plt.ylabel("Frequência")
    plt.grid(True)
    plt.show()


def plot_heatmap(dados: np.ndarray) -> None:
    """
    Cria um mapa de calor baseado na matriz de correlação.

    Args:
        dados (np.ndarray): Matriz (n_amostras, n_variaveis).
    """

    correlacao = np.corrcoef(dados, rowvar=False)

    plt.figure()
    plt.imshow(correlacao)
    plt.colorbar()
    plt.title("Mapa de Calor - Correlação")
    plt.show()

