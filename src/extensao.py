import re

# Expressão regular com múltiplos prefixos
PADRAO = re.compile(r"""
    (?<![^\W_])
    (?:CH|IN|RQ)-
    [0-9]{4}
    (?![^\W_])
""", re.VERBOSE)


def extrair_identificadores(texto):
    return PADRAO.findall(texto)


# Casos de teste
testes = [
    ("Chamado CH-1234 aberto.", ["CH-1234"]),
    ("Incidente IN-5678 registrado.", ["IN-5678"]),
    ("Requisição RQ-0042 recebida.", ["RQ-0042"]),
    ("CH-1234, IN-5678 e RQ-0042",
     ["CH-1234", "IN-5678", "RQ-0042"]),
    ("AB-1234", []),
    ("XIN-1234", []),
    ("RQ-12345", []),
    ("CH-1234B", []),
    ("IN-12A4", []),
    ("ÁRQ-1234", []),
    ("IN-1234ç", []),
    ("RQ-１２３４", []),
    ("_IN-1234_", ["IN-1234"]),
    ("(RQ-0000)", ["RQ-0000"]),
    ("in-1234", []),
    ("CH-1234, AB-5678 e RQ-9999",
     ["CH-1234", "RQ-9999"]),
    ("", [])
]

aprovados = 0
reprovados = 0

print("=== TESTES DO DESAFIO DE EXTENSÃO ===\n")

for numero, (texto, esperado) in enumerate(testes, start=1):
    obtido = extrair_identificadores(texto)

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