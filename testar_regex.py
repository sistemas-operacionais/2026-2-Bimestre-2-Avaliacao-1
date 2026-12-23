import re

padrao_inicial = re.compile(
    r"(?<![A-Za-z0-9])CH-[0-9]{4}(?![A-Za-z0-9])"
)

padrao = re.compile(r"""
    (?<![^\W_])  # Sem letra ou algarismo antes
    CH-          # Prefixo obrigatório
    [0-9]{4}     # Quatro algarismos ASCII
    (?![^\W_])   # Sem letra ou algarismo depois
""", re.VERBOSE)

print("Falha da primeira proposta:")
print(padrao_inicial.findall("éCH-2048"))
print("Esperado: []")

casos = [
    ("Chamado CH-2048 aberto", ["CH-2048"]),
    ("(CH-0007)", ["CH-0007"]),
    ("CH-9999", ["CH-9999"]),
    ("XCH-2048", []),
    ("CH-20480", []),
    ("CH-20A8", []),
    ("", []),
    ("CH-2048 no começo", ["CH-2048"]),
    ("No fim CH-0007", ["CH-0007"]),
    ("CH-2048, CH-0007.", ["CH-2048", "CH-0007"]),
    ("CH-2048 CH-2048", ["CH-2048", "CH-2048"]),
    ("éCH-2048", []),
    ("CH-2048ç", []),
    ("1CH-2048", []),
    ("CH-2048A", []),
    ("CH-123", []),
    ("ch-2048", []),
    ("CH-２０４８", []),
    ("CH-٢٠٤٨", []),
    ("_CH-2048_", ["CH-2048"]),
    ("CH-2048\nCH-0007", ["CH-2048", "CH-0007"]),
    ("中CH-2048", []),
    ("CH-2048²", []),
    ("CH-2048-CH-0007", ["CH-2048", "CH-0007"]),
]

for texto, esperado in casos:
    obtido = padrao.findall(texto)

    assert obtido == esperado, (
        f"Entrada: {texto!r}; "
        f"obtido: {obtido}; esperado: {esperado}"
    )

print(f"Versão final: {len(casos)} testes passaram.")

# Extensão: aceitar os prefixos CH e INC.
padrao_estendido = re.compile(
    r"(?<![^\W_])(?:CH|INC)-[0-9]{4}(?![^\W_])"
)

casos_extras = [
    ("CH-2048 e INC-0007", ["CH-2048", "INC-0007"]),
    ("XINC-0007 INC-00070 éINC-0007", []),
]

for texto, esperado in casos_extras:
    obtido = padrao_estendido.findall(texto)

    assert obtido == esperado, (
        f"Entrada: {texto!r}; "
        f"obtido: {obtido}; esperado: {esperado}"
    )

print(f"Extensão: {len(casos_extras)} testes passaram.")