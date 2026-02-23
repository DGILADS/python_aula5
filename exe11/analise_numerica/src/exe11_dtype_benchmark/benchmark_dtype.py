"""
Benchmark para comparação de diferentes tipos de dados
(int32, int8 e bool) em arrays binários esparsos.

Analisa:
- Consumo de memória
- Tempo de processamento na contagem de não nulos
"""

import time
import numpy as np


def gerar_array(tamanho: int,
                proporcao_uns: float,
                dtype) -> np.ndarray:
    """
    Gera array binário esparso com dtype específico.

    Args:
        tamanho (int): Número de elementos.
        proporcao_uns (float): Probabilidade de valores 1.
        dtype: Tipo de dado do NumPy.

    Returns:
        np.ndarray
    """

    array = np.random.binomial(1, proporcao_uns, tamanho)
    return array.astype(dtype)


def medir_tempo_contagem(array: np.ndarray) -> float:
    """
    Mede tempo para contagem de valores não nulos.
    """

    inicio = time.perf_counter()
    np.count_nonzero(array)
    fim = time.perf_counter()

    return fim - inicio


def main() -> None:
    """
    Executa benchmark comparativo entre diferentes dtypes.
    """

    np.random.seed(42)

    tamanho = 5_000_000
    proporcao = 0.1

    dtypes = [np.int32, np.int8, np.bool_]

    print(f"Total de elementos: {tamanho:,}\n")

    for dtype in dtypes:
        array = gerar_array(tamanho, proporcao, dtype)

        memoria_mb = array.nbytes / (1024 ** 2)
        tempo = medir_tempo_contagem(array)
        total_uns = np.count_nonzero(array)

        print(f"Tipo: {dtype}")
        print(f"Memória utilizada: {memoria_mb:.2f} MB")
        print(f"Tempo de contagem: {tempo:.6f} s")
        print(f"Total de não nulos: {total_uns:,}")
        print("-" * 40)


if __name__ == "__main__":
    main()

