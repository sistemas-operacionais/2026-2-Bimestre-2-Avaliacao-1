import platform
import re
import sys
import unicodedata
from collections import Counter, defaultdict

# ---------------------------------------------------------------------------
# V2 em análise: copiada sem nenhuma modificação.
# ---------------------------------------------------------------------------
COMBINANTES = r"[\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F]"

PADRAO_CHAMADO = re.compile(
    rf"(?<![^\W_]|{COMBINANTES})CH-[0-9]{{4}}(?![^\W_]|{COMBINANTES})"
)


def extrair_chamados(texto):
    return re.findall(PADRAO_CHAMADO, texto)


# ---------------------------------------------------------------------------
# Diagnóstico
# ---------------------------------------------------------------------------
CODIGO = "CH-2048"
POSICOES = {
    "antes": lambda c: c + CODIGO,
    "depois": lambda c: CODIGO + c,
}
FALSO_POSITIVO = "falso positivo"    # a V2 extrai, mas deveria bloquear
FALSO_NEGATIVO = "falso negativo"    # a V2 bloqueia, mas deveria extrair
NAO_ATRIBUIDO = "não atribuído"      # a V2 bloqueia uma posição sem caractere


def deve_bloquear(categoria):
    """Regra de referência: só L*, N* e M* bloqueiam. O '_' é Pc, logo é aceito."""
    return categoria[0] in "LNM"


def classificar(categoria, extraiu):
    """Retorna o tipo de divergência ou None se a V2 agiu como esperado."""
    if extraiu != deve_bloquear(categoria):
        return None
    if categoria == "Cn":
        return NAO_ATRIBUIDO         # não é erro confirmado: contado à parte
    return FALSO_POSITIVO if extraiu else FALSO_NEGATIVO


def diagnosticar():
    testados = Counter()             # categoria -> quantidade de caracteres
    divergencias = defaultdict(list) # (tipo, posição, categoria) -> caracteres
    substitutos = 0

    # sys.maxunicode é 0x10FFFF, o limite definido pelo padrão Unicode.
    for ponto in range(sys.maxunicode + 1):
        caractere = chr(ponto)
        categoria = unicodedata.category(caractere)

        # Substitutos (Cs, U+D800-U+DFFF) existem só para o UTF-16 e não são
        # valores escalares: não representam caracteres em texto válido.
        if categoria == "Cs":
            substitutos += 1
            continue

        testados[categoria] += 1
        for posicao, montar in POSICOES.items():
            extraiu = extrair_chamados(montar(caractere)) == [CODIGO]
            tipo = classificar(categoria, extraiu)
            if tipo:
                divergencias[tipo, posicao, categoria].append(caractere)
    return testados, divergencias, substitutos


def total(divergencias, tipo, posicao, categoria=None):
    return sum(len(chars) for (t, p, c), chars in divergencias.items()
               if t == tipo and p == posicao and categoria in (None, c))


def apresentar(testados, divergencias, substitutos):
    n = sum(testados.values())
    print(f"Python {platform.python_version()} | Unicode {unicodedata.unidata_version}")
    print(f"Pontos de código:           {n + substitutos:>9}")
    print(f"Substitutos não testados:   {substitutos:>9}")
    print(f"Testados:                   {n:>9}  ({n * len(POSICOES)} verificações)")
    print(f"  atribuídos:               {n - testados['Cn']:>9}")
    print(f"  não atribuídos (Cn):      {testados['Cn']:>9}")

    print("\nDIVERGÊNCIAS POR TIPO     antes  depois")
    for tipo in (FALSO_POSITIVO, FALSO_NEGATIVO, NAO_ATRIBUIDO):
        a, d = (total(divergencias, tipo, p) for p in POSICOES)
        print(f"  {tipo:<20} {a:>8} {d:>7}")

    print("\nPOR CATEGORIA (antes/depois)")
    print("cat  esperado  testados   falsos pos.   falsos neg.   não atrib.")
    for cat in sorted(testados):
        esperado = "bloquear" if deve_bloquear(cat) else "aceitar"
        colunas = ["/".join(str(total(divergencias, t, p, cat)) for p in POSICOES)
                   for t in (FALSO_POSITIVO, FALSO_NEGATIVO, NAO_ATRIBUIDO)]
        print(f"{cat:<4} {esperado:<8} {testados[cat]:>9}"
              + "".join(f"{c:>14}" for c in colunas))

    print("\nCONCENTRAÇÃO DOS FALSOS POSITIVOS (posição 'antes')")
    fp = total(divergencias, FALSO_POSITIVO, "antes")
    for cat in sorted(testados):
        q = total(divergencias, FALSO_POSITIVO, "antes", cat)
        if q:
            print(f"  {cat}: {q:>5} ({q / fp:.1%} do total; {q / testados[cat]:.1%} da categoria)")

    print("\nEXEMPLOS (primeiro, central e último de cada grupo)")
    for (tipo, posicao, cat), chars in sorted(divergencias.items()):
        print(f"[{tipo} | {posicao} | {cat}]")
        for c in dict.fromkeys((chars[0], chars[len(chars) // 2], chars[-1])):
            texto = POSICOES[posicao](c)
            nome = unicodedata.name(c, "<sem nome>")
            print(f"  U+{ord(c):04X} {nome}: "
                  f"extrair_chamados({texto!a}) -> {extrair_chamados(texto)}")


if __name__ == "__main__":
    apresentar(*diagnosticar())