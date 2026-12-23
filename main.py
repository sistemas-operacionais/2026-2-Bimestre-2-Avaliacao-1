"""Localiza identificadores CH- com quatro algarismos ASCII."""
import re


CHAMADO_RE = re.compile(r"""
    (?<![^\W_])  # início ou caractere que não seja letra/algarismo Unicode
    CH-
    [0-9]{4}     # exatamente quatro algarismos ASCII
    (?![^\W_])   # fim ou caractere que não seja letra/algarismo Unicode
""", re.VERBOSE)


def localizar_chamados(texto: str) -> list[str]:
    """Retorna os identificadores válidos, na ordem em que aparecem."""
    return CHAMADO_RE.findall(texto)


if __name__ == "__main__":
    exemplo = "Chamado CH-1234 aberto; (CH-0007)."
    print(localizar_chamados(exemplo))
