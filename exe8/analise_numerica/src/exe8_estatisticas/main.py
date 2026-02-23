"""
Execução de testes estatísticos com arrays extensos.

Este script gera um grande conjunto de valores aleatórios
e aplica funções estatísticas básicas do NumPy.
"""

import numpy as np
from exe8_estatisticas.estatisticas import (
    calcular_media,
    calcular_mediana,
    calcular_desvio_padrao
)


def main() -> None:
    """
    Gera um array grande de valores aleatórios e calcula
    média, mediana e desvio padrão.
    """

    # --------------------------------------------------------
    # 1. Definição do tamanho do array
    # --------------------------------------------------------
    tamanho: int = 1_000_000  # Um milhão de valores

    # --------------------------------------------------------
    # 2. Geração dos dados
    # --------------------------------------------------------
    np.random.seed(42)

    dados: np.ndarray = np.random.normal(
        loc=50.0,    # média teórica
        scale=10.0,  # desvio padrão teórico
        size=tamanho
    )

    print(f"Total de elementos: {tamanho:,}\n")

    # --------------------------------------------------------
    # 3. Cálculo das estatísticas
    # --------------------------------------------------------
    media: float = calcular_media(dados)
    mediana: float = calcular_mediana(dados)
    desvio: float = calcular_desvio_padrao(dados)

    # --------------------------------------------------------
    # 4. Exibição dos resultados
    # --------------------------------------------------------
    print(f"Média: {media:.4f}")
    print(f"Mediana: {mediana:.4f}")
    print(f"Desvio padrão: {desvio:.4f}")


if __name__ == "__main__":
    main()
