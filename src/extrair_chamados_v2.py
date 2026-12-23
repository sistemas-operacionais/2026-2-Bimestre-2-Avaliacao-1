import re

COMBINANTES = r"[\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F]"

PADRAO_CHAMADO = re.compile(
    rf"(?<![^\W_]|{COMBINANTES})CH-[0-9]{{4}}(?![^\W_]|{COMBINANTES})"
)


def extrair_chamados(texto):
    """Retorna a lista de códigos CH-NNNN, na ordem em que aparecem no texto."""
    return re.findall(PADRAO_CHAMADO, texto)


TESTES = [
    # Válidos da versão anterior
    ("O chamado CH-2048 foi aberto. O código CH-1024 está relacionado.",
     ["CH-2048", "CH-1024"]),
    ("CH-2048", ["CH-2048"]),
    ("(CH-0007)", ["CH-0007"]),
    ("Chamado CH-2048 aberto.", ["CH-2048"]),
    ("Códigos: CH-2048, CH-1024 e CH-0007.", ["CH-2048", "CH-1024", "CH-0007"]),
    ("CH-9999!", ["CH-9999"]),
    ("O chamado (CH-1234) foi registrado.", ["CH-1234"]),
    ("CH-2048 e CH-2048", ["CH-2048", "CH-2048"]),
    ("_CH-2048_", ["CH-2048"]),
    ("CH-2048-A", ["CH-2048"]),

    # Inválidos da versão anterior
    ("XCH-2048", []),
    ("CH-20480", []),
    ("CH-2048A", []),
    ("CH-20A8", []),
    ("ch-2048", []),
    ("CH-\uFF12\uFF10\uFF14\uFF18", []),  # algarismos de largura completa
    ("CH-123", []),
    ("CH-12345", []),
    ("9CH-2048", []),
    ("\u00E9CH-2048", []),                # é pré-composto antes
    ("CH-2048\u00E7", []),                # ç pré-composto depois
    ("CH-2048\uFF15", []),                # algarismo Unicode depois
    ("", []),

    # Correção: caracteres combinantes nas bordas
    ("CH-2048\u0301", []),                # contraexemplo que falhou
    ("e\u0301CH-2048", []),               # é decomposto antes
    ("CH-2048\u0327", []),                # cedilha combinante
    ("CH-2048\u0301\u0327", []),          # dois combinantes seguidos
    ("CH-2048\u1AB0", []),                # um caso de cada bloco adicional
    ("CH-2048\u1DC4", []),
    ("CH-2048\u20E3", []),
    ("CH-2048\uFE20", []),

    # Regressão: a correção não pode rejeitar códigos válidos
    ("e\u0301 CH-2048 e\u0301", ["CH-2048"]),       # combinantes separados
    ("CH-2048\u0301 CH-1024", ["CH-1024"]),         # só o primeiro é inválido
    ("CH-1024, CH-2048\u0301, CH-1024", ["CH-1024", "CH-1024"]),
    ("CH-2048\u00B4", ["CH-2048"]),                 # acento agudo não combinante
    ("[CH-2048]:CH-1024;", ["CH-2048", "CH-1024"]),
    ("\u201CCH-2048\u201D", ["CH-2048"]),           # aspas curvas
    ("__CH-2048__", ["CH-2048"]),
]


if __name__ == "__main__":
    falhas = 0
    for texto, esperado in TESTES:
        obtido = extrair_chamados(texto)
        ok = obtido == esperado
        falhas += not ok
        print(f"{'OK   ' if ok else 'FALHA'} {texto!a} -> {obtido} (esperado: {esperado})")
    print(f"\n{len(TESTES) - falhas} de {len(TESTES)} testes passaram")