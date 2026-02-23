"""
Módulo para geração e análise de arrays esparsos binários.

O array gerado contém apenas valores 0 e 1,
com aproximadamente 10% de valores iguais a 1,
simulando uma estrutura esparsa.
"""

import numpy as np


def gerar_array_esparso(tamanho: int,
                        proporcao_uns: float = 0.1) -> np.ndarray:
    """
    Gera um array unidimensional esparso de inteiros (0 ou 1).

    Args:
        tamanho (int): Número total de elementos.
        proporcao_uns (float): Proporção de valores 1.

    Returns:
        np.ndarray: Array binário esparso.
    """

    if not 0 <= proporcao_uns <= 1:
        raise ValueError("A proporção deve estar entre 0 e 1.")

    # Geração usando distribuição binomial
    return np.random.binomial(1, proporcao_uns, tamanho)


def contar_nao_nulos(array: np.ndarray) -> int:
    """
    Conta quantos valores não nulos existem no array.

    Args:
        array (np.ndarray): Array binário.

    Returns:
        int: Quantidade de valores diferentes de zero.
    """

    return np.count_nonzero(array)

