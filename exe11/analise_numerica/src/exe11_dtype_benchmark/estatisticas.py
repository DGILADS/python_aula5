"""
Módulo para cálculos estatísticos básicos em arrays extensos.

Inclui funções para cálculo de:
- Média
- Mediana
- Desvio padrão
"""

import numpy as np


def calcular_media(dados: np.ndarray) -> float:
    """Retorna a média dos valores."""
    return np.mean(dados)


def calcular_mediana(dados: np.ndarray) -> float:
    """Retorna a mediana dos valores."""
    return np.median(dados)


def calcular_desvio_padrao(dados: np.ndarray) -> float:
    """Retorna o desvio padrão dos valores."""
    return np.std(dados)

