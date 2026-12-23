import re

# Expressão regular refinada
PADRAO = re.compile(r"""
    (?<![^\W_])
    CH-
    [0-9]{4}
    (?![^\W_])
""", re.VERBOSE)


def extrair_chamados(texto):
    return PADRAO.findall(texto)


# Casos de teste
testes = [
    ("Chamado CH-1234 aberto.", ["CH-1234"]),
    ("(CH-0042)", ["CH-0042"]),
    ("CH-1000 e CH-2000", ["CH-1000", "CH-2000"]),
    ("XCH-1234", []),
    ("CH-12345", []),
    ("CH-12A4", []),
    ("CH-1234B", []),
    ("CH-123", []),
    ("ch-1234", []),
    ("", []),

    # Testes adicionais
    ("ÁCH-1234", []),
    ("CH-1234ç", []),
    ("9CH-1234", []),
    ("CH-１２３４", []),
    ("_CH-1234_", ["CH-1234"]),
    ("CH-1234,CH-5678", ["CH-1234", "CH-5678"]),
    ("CH-0000", ["CH-0000"]),
    ("CH-9999", ["CH-9999"]),
    ("CH-1234²", []),
    ("中CH-1234", [])
]

aprovados = 0
reprovados = 0

print("=== TESTES DA SOLUÇÃO REFINADA ===\n")

for numero, (texto, esperado) in enumerate(testes, start=1):
    obtido = extrair_chamados(texto)

    print(f"Teste {numero}")
    print(f"Entrada: {texto!r}")
    print(f"Esperado: {esperado}")
    print(f"Obtido: {obtido}")

    try:
        assert obtido == esperado
        print("Resultado: APROVADO")
        aprovados += 1

    except AssertionError:
        print("Resultado: REPROVADO")
        reprovados += 1

    print("-" * 40)

print("\n=== RESULTADO FINAL ===")
print(f"Total de testes: {len(testes)}")
print(f"Aprovados: {aprovados}")
print(f"Reprovados: {reprovados}")