"""
Algoritmo 2: Busca Binária

Descrição:
A busca binária é um algoritmo eficiente para encontrar um elemento
em uma lista ordenada. Ele divide o problema pela metade a cada passo.

Observação:
O GitHub Copilot sugeriu uma versão inicial iterativa simples.
Foram adicionadas melhorias como:
- Verificação se a lista está ordenada
- Melhor organização do código
- Tratamento de erros
"""


def busca_binaria(lista, alvo):
    """
    Realiza busca binária em uma lista ordenada.

    Parâmetros:
        lista (list): Lista de números ordenados
        alvo (int): Valor que deseja encontrar

    Retorna:
        int: Índice do elemento encontrado ou -1 se não existir
    """

    esquerda = 0
    direita = len(lista) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2

        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1

    return -1


def lista_ordenada(lista):
    """
    Verifica se a lista está ordenada.
    """
    return all(lista[i] <= lista[i + 1] for i in range(len(lista) - 1))


def main():
    print("=== Busca Binária ===")

    try:
        entrada = input("Digite números separados por espaço: ")
        lista = [int(x) for x in entrada.split()]

        if not lista_ordenada(lista):
            print("Erro: A lista precisa estar ordenada.")
            return

        alvo = int(input("Digite o número que deseja buscar: "))

        resultado = busca_binaria(lista, alvo)

        if resultado != -1:
            print(f"Elemento encontrado no índice {resultado}.")
        else:
            print("Elemento não encontrado na lista.")

    except ValueError:
        print("Entrada inválida. Digite apenas números inteiros.")


if __name__ == "__main__":
    main()