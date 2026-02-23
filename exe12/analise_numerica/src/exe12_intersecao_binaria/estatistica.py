import numpy as np


def media_movel(valores: np.ndarray, janela: int) -> np.ndarray:
    """
    Calcula a média móvel simples de um array 1D.

    Args:
        valores (np.ndarray): Array 1D de valores numéricos.
        janela (int): Tamanho da janela da média móvel.

    Returns:
        np.ndarray: Array contendo as médias móveis.

    Raises:
        ValueError: Se a janela for inválida.
    """

    if janela <= 0:
        raise ValueError("O tamanho da janela deve ser maior que zero.")

    if janela > len(valores):
        raise ValueError("A janela não pode ser maior que o array.")

    if valores.ndim != 1:
        raise ValueError("O array deve ser unidimensional.")

    kernel = np.ones(janela) / janela
    return np.convolve(valores, kernel, mode="valid")
