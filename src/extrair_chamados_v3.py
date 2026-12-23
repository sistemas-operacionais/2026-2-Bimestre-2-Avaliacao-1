import platform
import re
import unicodedata

# A regex só localiza candidatos; as fronteiras são validadas em Python.
PADRAO_CANDIDATO = re.compile(r"CH-[0-9]{4}")


def fronteira_anterior_valida(texto, inicio):
    """Verifica se o que vem antes do candidato permite a extração."""
    if inicio == 0:
        return True

    # Recua por todas as marcas combinantes até o caractere-base.
    i = inicio - 1
    while i >= 0 and unicodedata.category(texto[i])[0] == "M":
        i -= 1

    # Só havia marcas até o início do texto: sem caractere-base, rejeita.
    if i < 0:
        return False
    return unicodedata.category(texto[i])[0] not in "LN"


def fronteira_posterior_valida(texto, fim):
    """Verifica se o que vem depois do candidato permite a extração."""
    return fim == len(texto) or unicodedata.category(texto[fim])[0] not in "LNM"


def extrair_chamados(texto):
    """Retorna a lista de códigos CH-NNNN, na ordem em que aparecem no texto."""
    return [
        candidato.group()
        for candidato in PADRAO_CANDIDATO.finditer(texto)
        if fronteira_anterior_valida(texto, candidato.start())
        and fronteira_posterior_valida(texto, candidato.end())
    ]


TESTES_V2 = [
    # Válidos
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
    # Inválidos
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
    # Caracteres combinantes nas bordas
    ("CH-2048\u0301", []),
    ("e\u0301CH-2048", []),
    ("CH-2048\u0327", []),
    ("CH-2048\u0301\u0327", []),
    ("CH-2048\u1AB0", []),
    ("CH-2048\u1DC4", []),
    ("CH-2048\u20E3", []),
    ("CH-2048\uFE20", []),
    # Regressão da V2
    ("e\u0301 CH-2048 e\u0301", ["CH-2048"]),
    ("CH-2048\u0301 CH-1024", ["CH-1024"]),
    ("CH-1024, CH-2048\u0301, CH-1024", ["CH-1024", "CH-1024"]),
    ("CH-2048\u00B4", ["CH-2048"]),
    ("[CH-2048]:CH-1024;", ["CH-2048", "CH-1024"]),
    ("\u201CCH-2048\u201D", ["CH-2048"]),
    ("__CH-2048__", ["CH-2048"]),
]

TESTES_V3 = [
    # Marcas depois do código: sempre bloqueiam
    ("CH-2048\u0483", []),                     # Mn
    ("CH-2048\u0903", []),                     # Mc
    ("CH-2048\u0488", []),                     # Me
    ("CH-2048\uFE0F", []),                     # Mn: seletor de apresentação
    ("CH-2048\u0903\u0488\u0301", []),         # Mc + Me + Mn
    # Marcas antes, com letra ou número como base: bloqueiam
    ("\u0430\u0483CH-2048", []),               # letra cirílica + Mn
    ("\u0915\u093FCH-2048", []),               # letra devanágari + Mc
    ("\u0430\u0488CH-2048", []),               # letra cirílica + Me
    ("5\u0301CH-2048", []),                    # algarismo + Mn
    ("1\uFE0F\u20E3CH-2048", []),              # emoji de tecla: a base é o 1
    ("e\u0301\u0327\u0488CH-2048", []),        # letra + três marcas
    ("e" + "\u0301" * 50 + "CH-2048", []),     # letra + 50 marcas
    # Marcas antes, sem caractere-base: bloqueiam
    ("\u0483CH-2048", []),
    ("\u0301\u0483CH-2048", []),
    # Marcas antes, com outra base: não bloqueiam
    ("\u26A0\uFE0FCH-2048", ["CH-2048"]),      # emoji de alerta + Mn
    ("\u2764\uFE0FCH-2048", ["CH-2048"]),      # emoji de coração + Mn
    ("\u26A0\u20DDCH-2048", ["CH-2048"]),      # símbolo + Me
    ("\U0001D158\U0001D165CH-2048", ["CH-2048"]),   # símbolo musical + Mc
    ("\u26A0\uFE0F\u20DDCH-2048", ["CH-2048"]),     # símbolo + duas marcas
    ("(\u0301CH-2048)", ["CH-2048"]),          # pontuação + Mn
    ("_\u0301CH-2048", ["CH-2048"]),           # underscore + Mn
    ("e\u26A0\uFE0FCH-2048", ["CH-2048"]),     # a base é o emoji, não o e
    ("\u26A0\uFE0FCH-2048A", []),              # a outra borda ainda é validada
    # Separadores, repetidos e adjacentes
    ("(CH-2048)", ["CH-2048"]),
    ("CH-2048/CH-1024", ["CH-2048", "CH-1024"]),
    ("CH-2048_CH-1024", ["CH-2048", "CH-1024"]),
    ("CH-2048CH-1024", []),
    ("CH-2048\u0301CH-1024", []),              # a base da marca é o 8
    ("CH-2048,CH-2048,CH-1024,CH-2048",
     ["CH-2048", "CH-2048", "CH-1024", "CH-2048"]),
    ("CH-2048\nCH-1024", ["CH-2048", "CH-1024"]),
    # Caracteres não ASCII que não bloqueiam
    ("\u2705CH-2048\u2705", ["CH-2048"]),      # emoji sem seletor
    ("\U0001F44D\U0001F3FDCH-2048", ["CH-2048"]),   # emoji com tom de pele
    ("\u20ACCH-2048\u20AC", ["CH-2048"]),      # símbolo do euro
    ("\u2014CH-2048\u2014", ["CH-2048"]),      # travessão
    ("\u3010CH-2048\u3011", ["CH-2048"]),      # colchetes asiáticos
    ("\u00A0CH-2048\u00A0", ["CH-2048"]),      # espaço não separável
    # Limitação documentada: caractere de formatação (Cf) não é L, N nem M
    ("A\u200DCH-2048", ["CH-2048"]),
    ("CH-2048\u200DA", ["CH-2048"]),
    ("_CH-2048", ["CH-2048"]),
    ("CH-2048_", ["CH-2048"]),
    ("\u0483CH-2048.", []),
]


def executar(titulo, testes):
    print(f"\n{titulo}")
    passaram = 0
    for texto, esperado in testes:
        obtido = extrair_chamados(texto)
        ok = obtido == esperado
        passaram += ok
        print(f"{'OK   ' if ok else 'FALHA'} {texto!a} -> {obtido} (esperado: {esperado})")
    print(f"{passaram} de {len(testes)} testes passaram")
    return passaram


if __name__ == "__main__":
    print(f"Python {platform.python_version()} | Unicode {unicodedata.unidata_version}")
    passaram = executar("TESTES HERDADOS DA V2", TESTES_V2)
    passaram += executar("TESTES NOVOS DA V3", TESTES_V3)
    print(f"\nTOTAL: {passaram} de {len(TESTES_V2) + len(TESTES_V3)} testes passaram")