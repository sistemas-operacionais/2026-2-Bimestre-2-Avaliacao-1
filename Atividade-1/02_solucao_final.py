import re

PADRAO_FINAL = re.compile(r"""
    (?<!\w)
    CH-
    [0-9]{4}
    (?!\w)
""", re.VERBOSE)

casos = {
    "Chamado CH-2048 aberto": ["CH-2048"],
    "(CH-0007)": ["CH-0007"],
    "XCH-2048": [],
    "CH-20480": [],
    "CH-20A8": [],
    "CH-1234 e CH-5678": ["CH-1234", "CH-5678"],
    "": [],
    "éCH-2048": [],
    "CH-2048ç": [],
    "_CH-2048": [],
    "CH-2048_": [],
    "CH-2048.": ["CH-2048"],
}

print("TESTES DA EXPRESSÃO FINAL")
for texto, esperado in casos.items():
    obtido = PADRAO_FINAL.findall(texto)

    assert obtido == esperado, (
        f"Teste falhou! Entrada: {texto!r}; "
        f"obtido: {obtido}; esperado: {esperado}"
    )

    print(f"PASSOU: entrada={texto!r} | resultado={obtido}")

print("\nTodos os testes passaram!")
