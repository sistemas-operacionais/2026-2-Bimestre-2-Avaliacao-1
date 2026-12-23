def localizar_codigos(texto):
    codigos = []
    prefixo = "CH-"

    for i in range(len(texto)):
        if texto[i:i + 3] != prefixo:
            continue

        inicio = i
        fim = i + 7

        # Verifica o caractere anterior
        if inicio > 0:
            anterior = texto[inicio - 1]

            if anterior.isalnum():
                continue

        # Verifica se existem quatro caracteres disponíveis
        if fim > len(texto):
            continue

        # Extrai os quatro algarismos
        numero = texto[i + 3:fim]

        # Verifica se são exatamente quatro algarismos ASCII
        if not (len(numero) == 4 and numero.isascii() and numero.isdigit()):
            continue

        # Verifica o caractere posterior
        if fim < len(texto):
            posterior = texto[fim]

            if posterior.isalnum():
                continue

        codigos.append(texto[inicio:fim])

    return codigos

casos = [
    "CH-2026",
    "CH-1992",
    "CH-1010",
    "XCH-2048",
    "CH-20480",
    "CH-20A8",
    "CH-0000",
    "CH-2026A",
    "_CH-2026_",
    "CH-٢٠٢٦"
]

for caso in casos:
    print(caso, "->", localizar_codigos(caso))