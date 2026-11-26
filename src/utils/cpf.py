"""Verifica se um CPF de usuário é válido pelos dígitos verificadores."""


def cpf_valido(cpf):
    digitos = "".join(caractere for caractere in str(cpf or "") if caractere.isdigit())
    if len(digitos) != 11 or digitos == digitos[0] * 11:
        return False

    def digito(base, peso_inicial):
        soma = sum(int(numero) * peso for numero, peso in zip(base, range(peso_inicial, 1, -1)))
        resto = soma % 11
        return "0" if resto < 2 else str(11 - resto)

    return digitos[9] == digito(digitos[:9], 10) and digitos[10] == digito(digitos[:10], 11)


def apenas_digitos(cpf):
    return "".join(caractere for caractere in str(cpf or "") if caractere.isdigit())
