"""
Projeto: Soma por Dimensões
Autor: Diego Gil
Python: 3.14.3
Descrição:
Recebe um array multidimensional e retorna
um único array contendo a soma em cada dimensão.
"""

from typing import Any
import numpy as np


def somar_todas_dimensoes(array: np.ndarray) -> np.ndarray:
    """
    Retorna um único array contendo a soma
    dos elementos ao longo de cada dimensão.

    Args:
        array (np.ndarray): Array multidimensional.

    Returns:
        np.ndarray: Array contendo as somas por eixo.
                    dtype=object é usado porque
                    cada eixo pode gerar arrays de formatos diferentes.
    """

    # Validação de tipo (boa prática profissional)
    if not isinstance(array, np.ndarray):
        raise TypeError("O parâmetro deve ser um numpy.ndarray")

    # array.ndim retorna o número de dimensões
    # Ex: 2D -> 2, 3D -> 3
    resultado = np.array(
        [np.sum(array, axis=eixo) for eixo in range(array.ndim)],
        dtype=object  # necessário pois cada soma pode ter formato diferente
    )

    return resultado


def main() -> None:
    """
    Função principal para teste.
    """

    # Exemplo 3D para demonstrar generalização
    array_exemplo = np.array([
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]]
    ])

    print("Array original:")
    print(array_exemplo)

    resultado = somar_todas_dimensoes(array_exemplo)

    print("\nSoma por dimensão:")
    for i, soma in enumerate(resultado):
        print(f"Eixo {i}:")
        print(soma)


if __name__ == "__main__":
    main()
