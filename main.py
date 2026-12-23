import re

padrao = re.compile(
    r'(?<![^\W_])CH-[0-9]{4}(?![^\W_])'
)

casos = {
    "CH-2026": True,
    "CH-1992": True,
    "CH-1010": True,

    "XCH-2048": False,
    "CH-20480": False,
    "CH-20A8": False,
}

for texto, esperado in casos.items():
    resultado = bool(padrao.search(texto))

    print(
        f"{texto}: {resultado} "
        f"(esperado: {esperado})"
    )

    assert resultado == esperado