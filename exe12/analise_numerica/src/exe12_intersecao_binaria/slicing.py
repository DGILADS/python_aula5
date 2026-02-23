"""
Módulo para demonstração de operações de slicing
em arrays NumPy tridimensionais (3D).
"""

import numpy as np


def criar_array_3d() -> np.ndarray:
    """
    Cria um array 3D de inteiros para testes.

    Returns:
        np.ndarray: Array 3D com formato (3, 4, 5).
    """
    return np.arange(60).reshape((3, 4, 5))


def exemplo_slices(array: np.ndarray) -> None:
    """
    Demonstra diferentes tipos de slicing em um array 3D.

    Args:
        array (np.ndarray): Array tridimensional.
    """

    print("Array original (3D):")
    print(array)
    print("\nShape:", array.shape)

    # ----------------------------------------------------
    # Slice 1: Primeiro bloco (dimensão 0)
    # ----------------------------------------------------
    print("\nPrimeiro bloco (array[0]):")
    print(array[0])

    # ----------------------------------------------------
    # Slice 2: Segunda linha de todos os blocos
    # ----------------------------------------------------
    print("\nSegunda linha de todos os blocos (array[:, 1, :]):")
    print(array[:, 1, :])

    # ----------------------------------------------------
    # Slice 3: Coluna específica
    # ----------------------------------------------------
    print("\nTerceira coluna de todos os blocos (array[:, :, 2]):")
    print(array[:, :, 2])

    # ----------------------------------------------------
    # Slice 4: Sub-bloco parcial
    # ----------------------------------------------------
    print("\nSub-bloco parcial (array[1:, 1:3, 2:4]):")
    print(array[1:, 1:3, 2:4])

