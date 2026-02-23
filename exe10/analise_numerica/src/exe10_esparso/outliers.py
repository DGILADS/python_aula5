"""
Módulo para detecção de outliers em dados multivariáveis.

Implementa dois métodos robustos:
- IQR (Interquartile Range)
- DBSCAN (Density-Based Spatial Clustering)
"""

from typing import Tuple
import numpy as np
from sklearn.cluster import DBSCAN


def detectar_outliers_iqr(dados: np.ndarray,
                          fator: float = 1.5) -> np.ndarray:
    """
    Detecta outliers utilizando o método IQR para cada dimensão.

    Args:
        dados (np.ndarray): Matriz (n_amostras, n_variaveis).
        fator (float): Multiplicador do IQR para definir limites.

    Returns:
        np.ndarray: Vetor booleano indicando outliers.
    """

    if dados.ndim != 2:
        raise ValueError("Os dados devem ser bidimensionais.")

    q1 = np.percentile(dados, 25, axis=0)
    q3 = np.percentile(dados, 75, axis=0)

    iqr = q3 - q1

    limite_inferior = q1 - fator * iqr
    limite_superior = q3 + fator * iqr

    mascara_outliers = (
        (dados < limite_inferior) |
        (dados > limite_superior)
    )

    # Se qualquer dimensão for outlier, classifica como outlier
    return np.any(mascara_outliers, axis=1)


def detectar_outliers_dbscan(dados: np.ndarray,
                             eps: float = 0.5,
                             min_samples: int = 5) -> np.ndarray:
    """
    Detecta outliers utilizando DBSCAN.

    Args:
        dados (np.ndarray): Matriz (n_amostras, n_variaveis).
        eps (float): Distância máxima entre pontos vizinhos.
        min_samples (int): Número mínimo de vizinhos para formar cluster.

    Returns:
        np.ndarray: Vetor booleano indicando outliers.
    """

    modelo = DBSCAN(eps=eps, min_samples=min_samples)
    labels = modelo.fit_predict(dados)

    # No DBSCAN, pontos com label -1 são outliers
    return labels == -1

