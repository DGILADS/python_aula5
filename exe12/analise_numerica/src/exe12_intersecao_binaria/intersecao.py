"""
Comparação entre duas abordagens para contar
quantas posições possuem valor 1 simultaneamente
em dois vetores binários.

1. Método tradicional (loop)
2. Método vetorizado com NumPy
"""

import time
import numpy as np


def gerar_array_esparso(tamanho: int,
                        proporcao: float = 0.1) -> np.ndarray:
    """
    Gera array binário esparso.
    """
    return np.random.binomial(1, proporcao, tamanho).astype(np.int8)


# -----------------------------------------------------------
# SOLUÇÃO 1 — LOOP TRADICIONAL
# -----------------------------------------------------------

def contar_match_loop(vetor1: np.ndarray,
                      vetor2: np.ndarray) -> int:
    """
    Conta posições onde ambos possuem 1 usando loop.
    """

    qtd_match = 0

    for i in range(len(vetor1)):
        if vetor1[i] == 1 and vetor2[i] == 1:
            qtd_match += 1

    return qtd_match


# -----------------------------------------------------------
# SOLUÇÃO 2 — PRODUTO VETORIZADO
# -----------------------------------------------------------

def contar_match_vetorizado(vetor1: np.ndarray,
                            vetor2: np.ndarray) -> int:
    """
    Usa multiplicação vetorial para contar interseção.
    """

    return int(np.sum(vetor1 * vetor2))


def main() -> None:
    """
    Executa benchmark comparativo.
    """

    np.random.seed(42)

    tamanho = 5_000_000

    vetor1 = gerar_array_esparso(tamanho)
    vetor2 = gerar_array_esparso(tamanho)

    # ------------------------------
    # Loop
    # ------------------------------
    inicio = time.perf_counter()
    resultado_loop = contar_match_loop(vetor1, vetor2)
    tempo_loop = time.perf_counter() - inicio

    # ------------------------------
    # Vetorizado
    # ------------------------------
    inicio = time.perf_counter()
    resultado_vet = contar_match_vetorizado(vetor1, vetor2)
    tempo_vet = time.perf_counter() - inicio

    print(f"Tamanho dos vetores: {tamanho:,}\n")

    print("Método LOOP:")
    print(f"Matches: {resultado_loop:,}")
    print(f"Tempo: {tempo_loop:.6f} s\n")

    print("Método VETORIZADO:")
    print(f"Matches: {resultado_vet:,}")
    print(f"Tempo: {tempo_vet:.6f} s")


if __name__ == "__main__":
    main()


