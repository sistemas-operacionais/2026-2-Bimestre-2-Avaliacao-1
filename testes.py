"""Testes reproduzíveis para main.localizar_chamados."""
from main import localizar_chamados


CASOS = [
    ("CH-2048", ["CH-2048"]),
    ("(CH-0007)", ["CH-0007"]),
    ("Chamado CH-1234 aberto", ["CH-1234"]),
    ("XCH-2048", []),
    ("CH-20480", []),
    ("CH-20A8", []),
    ("", []),
    ("CH-1111 no começo", ["CH-1111"]),
    ("no final CH-2222", ["CH-2222"]),
    ("[CH-3333], (CH-4444)!", ["CH-3333", "CH-4444"]),
    ("éCH-1234", []),
    ("CH-1234ç", []),
    ("CH-1234 CH-1234", ["CH-1234", "CH-1234"]),
    ("CH-12345 CH-123a CH-12", []),
    ("_CH-5678_", ["CH-5678"]),
    ("ñCH-5678 e CH-5678ö", []),
    ("CH-１２３４", []),  # algarismos fullwidth não são ASCII
]


def executar_testes() -> None:
    for entrada, esperado in CASOS:
        obtido = localizar_chamados(entrada)
        assert obtido == esperado, (
            f"Entrada {entrada!r}: obtido {obtido!r}; esperado {esperado!r}"
        )
    print(f"OK: {len(CASOS)} casos passaram.")


if __name__ == "__main__":
    executar_testes()
