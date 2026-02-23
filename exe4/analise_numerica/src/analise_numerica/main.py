"""
Módulo principal para execução do cálculo de média móvel.

Este script demonstra o uso da função `media_movel`
implementada no módulo `estatistica`, aplicando-a
a um array NumPy unidimensional.
"""

import numpy as np
from analise_numerica.estatistica import media_movel


def main() -> None:
    """
    Função principal do programa.

    Cria um array NumPy de exemplo, aplica o cálculo
    da média móvel com uma janela definida e imprime
    os resultados no console.
    """

    # Criação do array de valores numéricos
    valores: np.ndarray = np.array([10, 20, 30, 40, 50, 60])

    print("Array original:")
    print(valores)

    # Definição do tamanho da janela da média móvel
    tamanho_janela: int = 3

    # Cálculo da média móvel
    resultado: np.ndarray = media_movel(valores, tamanho_janela)

    print(f"\nMédia móvel (janela = {tamanho_janela}):")
    print(resultado)


# Ponto de entrada do script
if __name__ == "__main__":
    main()
