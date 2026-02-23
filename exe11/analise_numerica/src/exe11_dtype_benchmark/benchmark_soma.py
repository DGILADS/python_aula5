"""
Módulo de Benchmark para Métodos de Soma Numérica.

Este script compara o tempo de execução de diferentes abordagens
para calcular a soma dos elementos de um array NumPy de grande porte.

Métodos analisados:
- Loop tradicional em Python (for)
- Função built-in sum()
- numpy.sum()
- numpy.add.reduce()

Objetivo:
Demonstrar diferenças de performance entre código Python puro
e operações vetorizadas implementadas em C pelo NumPy.
"""

import time
from typing import Callable, Dict
import numpy as np


def soma_for(valores: np.ndarray) -> float:
    """
    Realiza a soma dos elementos utilizando um loop explícito em Python.

    Args:
        valores (np.ndarray): Array unidimensional de valores numéricos.

    Returns:
        float: Soma total dos elementos.
    """
    total: float = 0.0

    # Iteração elemento a elemento (interpretação Python)
    for v in valores:
        total += v

    return total


def soma_builtin(valores: np.ndarray) -> float:
    """
    Realiza a soma utilizando a função built-in do Python.

    Args:
        valores (np.ndarray): Array unidimensional de valores numéricos.

    Returns:
        float: Soma total dos elementos.
    """
    return sum(valores)


def soma_numpy(valores: np.ndarray) -> float:
    """
    Realiza a soma utilizando a função vetorizada np.sum().

    Args:
        valores (np.ndarray): Array unidimensional de valores numéricos.

    Returns:
        float: Soma total dos elementos.
    """
    return np.sum(valores)


def soma_reduce(valores: np.ndarray) -> float:
    """
    Realiza a soma utilizando np.add.reduce(),
    que aplica a operação de redução diretamente em nível vetorizado.

    Args:
        valores (np.ndarray): Array unidimensional de valores numéricos.

    Returns:
        float: Soma total dos elementos.
    """
    return np.add.reduce(valores)


def medir_tempo(funcao: Callable[[np.ndarray], float],
                valores: np.ndarray) -> float:
    """
    Mede o tempo de execução de uma função de soma.

    Args:
        funcao (Callable): Função que recebe um np.ndarray e retorna float.
        valores (np.ndarray): Array a ser processado.

    Returns:
        float: Tempo de execução em segundos.
    """

    # Captura o tempo inicial com alta precisão
    inicio: float = time.perf_counter()

    resultado: float = funcao(valores)

    # Captura o tempo final
    fim: float = time.perf_counter()

    print(f"{funcao.__name__:<15} Resultado: {resultado:.2f}")

    # Retorna o tempo total de execução
    return fim - inicio


def main() -> None:
    """
    Função principal que executa o benchmark comparativo.

    Gera um array NumPy de grande porte e mede o tempo de execução
    de diferentes estratégias de soma.
    """

    # Definição do tamanho do array (10 milhões de elementos)
    tamanho: int = 10_000_000

    # Geração de valores aleatórios no intervalo [0, 1)
    valores: np.ndarray = np.random.rand(tamanho)

    print(f"Benchmark com {tamanho:,} elementos\n")

    tempos: Dict[str, float] = {}

    # Lista de métodos a serem testados
    metodos = [
        soma_for,
        soma_builtin,
        soma_numpy,
        soma_reduce
    ]

    # Execução do benchmark para cada método
    for metodo in metodos:
        tempo_execucao: float = medir_tempo(metodo, valores)
        tempos[metodo.__name__] = tempo_execucao
        print(f"Tempo: {tempo_execucao:.6f} segundos\n")

    # Exibição consolidada dos resultados
    print("Resumo final:")
    for nome, tempo in tempos.items():
        print(f"{nome:<15} {tempo:.6f} s")


# Ponto de entrada do script
if __name__ == "__main__":
    main()

