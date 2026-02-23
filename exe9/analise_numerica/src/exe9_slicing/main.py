"""
Execução de testes de slicing em array 3D de inteiros.
"""

from exe9_slicing.slicing import (
    criar_array_3d,
    exemplo_slices
)


def main() -> None:
    """
    Cria um array 3D e executa exemplos de slicing.
    """

    array = criar_array_3d()
    exemplo_slices(array)


if __name__ == "__main__":
    main()
