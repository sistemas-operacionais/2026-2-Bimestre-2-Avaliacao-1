"""Extração de códigos de chamados no formato CH- seguido de 4 dígitos ASCII."""

import re

PADRAO_CHAMADO = re.compile(
    r"""
    (?<![^\W_])  # antes não pode haver letra ou número Unicode
    CH-
    [0-9]{4}     # exatamente quatro algarismos ASCII
    (?![^\W_])  # depois não pode haver letra ou número Unicode
    """,
    re.VERBOSE,
)


def extrair_chamados(texto: str) -> list[str]:
    """Retorna todos os códigos válidos encontrados no texto."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    return PADRAO_CHAMADO.findall(texto)


if __name__ == "__main__":
    exemplos = [
        "Chamado CH-2048 aberto.",
        "(CH-0007) e CH-1234.",
        "XCH-2048 não é válido.",
        "CH-20480 também não é válido.",
    ]
    for exemplo in exemplos:
        print(f"{exemplo!r} -> {extrair_chamados(exemplo)}")
