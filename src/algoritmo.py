"""
Algoritmo 1: Verificação de número primo

Descrição:
Este algoritmo verifica se um número é primo.
Um número primo é aquele que só é divisível por 1 e por ele mesmo.

Observação:
A versão inicial sugerida pelo GitHub Copilot verificava todos os números até N.
Foi otimizada para verificar apenas até a raiz quadrada de N,
melhorando a performance.
"""

import math


def eh_primo(numero: int) -> bool:
    """
    Verifica se um número é primo.

    Parâmetros:
        numero (int): Número a ser verificado

    Retorna:
        bool: True se for primo, False caso contrário
    """

    # Números menores que 2 não são primos
    if numero < 2:
        return False

    # 2 é o único número primo par
    if numero == 2:
        return True

    # Elimina todos os pares maiores que 2
    if numero % 2 == 0:
        return False

    # Verifica apenas até a raiz quadrada do número
    limite = int(math.sqrt(numero)) + 1

    for i in range(3, limite, 2):
        if numero % i == 0:
            return False

    return True


def main():
    print("=== Verificador de Número Primo ===")

    try:
        numero = int(input("Digite um número inteiro: "))

        if eh_primo(numero):
            print(f"O número {numero} é primo.")
        else:
            print(f"O número {numero} NÃO é primo.")

    except ValueError:
        print("Por favor, digite um número inteiro válido.")


if __name__ == "__main__":
    main()