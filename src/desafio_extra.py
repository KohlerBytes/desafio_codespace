"""
Desafio Extra: Validador de CPF

Descrição:
Este algoritmo valida um CPF com base no cálculo dos dígitos verificadores.

Regras:
- Remove caracteres não numéricos
- Verifica se tem 11 dígitos
- Calcula os dois dígitos verificadores
"""

import re


def limpar_cpf(cpf: str) -> str:
    """
    Remove tudo que não for número.
    """
    return re.sub(r'\D', '', cpf)


def cpf_valido(cpf: str) -> bool:
    """
    Verifica se o CPF é válido.
    """

    cpf = limpar_cpf(cpf)

    # Verifica tamanho
    if len(cpf) != 11:
        return False

    # Elimina CPFs com todos os dígitos iguais (ex: 11111111111)
    if cpf == cpf[0] * 11:
        return False

    # Cálculo do primeiro dígito verificador
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    digito1 = (soma * 10) % 11
    digito1 = 0 if digito1 == 10 else digito1

    # Cálculo do segundo dígito verificador
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    digito2 = (soma * 10) % 11
    digito2 = 0 if digito2 == 10 else digito2

    # Verifica se os dígitos conferem
    return cpf[-2:] == f"{digito1}{digito2}"


def formatar_cpf(cpf: str) -> str:
    """
    Formata o CPF no padrão XXX.XXX.XXX-XX
    """
    cpf = limpar_cpf(cpf)
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


def main():
    print("=== Validador de CPF ===")

    cpf_input = input("Digite um CPF: ")

    if cpf_valido(cpf_input):
        print(f"CPF válido: {formatar_cpf(cpf_input)}")
    else:
        print("CPF inválido.")


if __name__ == "__main__":
    main()