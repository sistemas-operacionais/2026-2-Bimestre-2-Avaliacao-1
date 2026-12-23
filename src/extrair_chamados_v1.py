import re

PADRAO_CHAMADO = re.compile(r"(?<![^\W_])CH-[0-9]{4}(?![^\W_])")


def extrair_chamados(texto):
    """Retorna a lista de códigos CH-NNNN, na ordem em que aparecem no texto."""
    return re.findall(PADRAO_CHAMADO, texto)


TESTES = [
    # Válidos
    ("O chamado CH-2048 foi aberto. O código CH-1024 está relacionado.",
     ["CH-2048", "CH-1024"]),
    ("CH-2048", ["CH-2048"]),
    ("(CH-0007)", ["CH-0007"]),
    ("Chamado CH-2048 aberto.", ["CH-2048"]),
    ("Códigos: CH-2048, CH-1024 e CH-0007.", ["CH-2048", "CH-1024", "CH-0007"]),
    ("CH-9999!", ["CH-9999"]),
    ("O chamado (CH-1234) foi registrado.", ["CH-1234"]),
    ("CH-2048 e CH-2048", ["CH-2048", "CH-2048"]),  # repetidos são mantidos
    # Inválidos
    ("XCH-2048", []),
    ("CH-20480", []),
    ("CH-2048A", []),
    ("CH-20A8", []),
    ("ch-2048", []),
    ("CH-２０４８", []),
    ("CH-123", []),
    ("CH-12345", []),
    ("9CH-2048", []),      # número antes do prefixo
    ("éCH-2048", []),      # letra acentuada antes
    ("CH-2048ç", []),      # letra acentuada depois
    ("CH-2048５", []),     # algarismo Unicode depois
    ("", []),
    # Casos de interpretação (ver ambiguidades)
    ("_CH-2048_", ["CH-2048"]),
    ("CH-2048-A", ["CH-2048"]),
    ("a_CH-2048_b", ["CH-2048"]),  # C01
    ("CH-2048/CH-1024", ["CH-2048", "CH-1024"]),  # C04
    ("CH-2048CH-1024", []),        # C05
    ("CH-2048\u0301", []),
]


if __name__ == "__main__":
    falhas = 0
    for texto, esperado in TESTES:
        obtido = extrair_chamados(texto)
        ok = obtido == esperado
        falhas += not ok
        print(f"{'OK   ' if ok else 'FALHA'} {texto!r} -> {obtido}")
    print(f"\n{len(TESTES) - falhas} de {len(TESTES)} testes passaram")
