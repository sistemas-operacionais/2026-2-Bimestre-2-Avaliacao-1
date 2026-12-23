import re

# Primeira hipótese: localizar códigos CH- seguidos de quatro algarismos.
PADRAO_INICIAL = re.compile(
    r"(?<![A-Za-z0-9])CH-[0-9]{4}(?![A-Za-z0-9])"
)

casos = {
    "Chamado CH-2048 aberto": ["CH-2048"],
    "(CH-0007)": ["CH-0007"],
    "XCH-2048": [],
    "CH-20480": [],
    "CH-20A8": [],
    "CH-1234 e CH-5678": ["CH-1234", "CH-5678"],
    "": [],
    # Contraexemplo: a expressão inicial pode aceitar letra acentuada
    # imediatamente antes do código.
    "éCH-2048": [],
}

print("TESTES DA PRIMEIRA HIPÓTESE")
for texto, esperado in casos.items():
    obtido = PADRAO_INICIAL.findall(texto)
    status = "PASSOU" if obtido == esperado else "FALHOU"
    print(f"{status}: entrada={texto!r} | obtido={obtido} | esperado={esperado}")

print("\nObserve o caso 'éCH-2048': ele revela uma limitação da primeira hipótese.")
