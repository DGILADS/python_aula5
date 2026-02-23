"""
Execução de teste para geração de array binário esparso.
"""

import numpy as np
from exe10_esparso.esparso import (
    gerar_array_esparso,
    contar_nao_nulos
)


def main() -> None:
    """
    Gera um grande array binário esparso e
    calcula a quantidade de valores não nulos.
    """

    np.random.seed(42)

    # --------------------------------------------------------
    # 1. Definição do tamanho
    # --------------------------------------------------------
    tamanho: int = 1_000_000  # Um milhão de elementos

    # --------------------------------------------------------
    # 2. Geração do array esparso
    # --------------------------------------------------------
    array: np.ndarray = gerar_array_esparso(
        tamanho=tamanho,
        proporcao_uns=0.1  # 10% de valores 1
    )

    # --------------------------------------------------------
    # 3. Contagem de valores não nulos
    # --------------------------------------------------------
    total_uns: int = contar_nao_nulos(array)

    print(f"Total de elementos: {tamanho:,}")
    print(f"Total de valores 1 (não nulos): {total_uns:,}")
    print(f"Proporção real: {total_uns / tamanho:.4f}")


if __name__ == "__main__":
    main()
