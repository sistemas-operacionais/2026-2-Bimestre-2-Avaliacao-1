# Engenharia de prompts e expressões regulares em Python

Aluno: Iago Vinícius Souza de Sales
Matrícula: 20261014040027

## Requisitos

- Formato CH- seguido de exatamente quatro algarismos ASCII.
- Não aceite correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código.

## Prompt inicial

Você é um assistente de programação que explica suas decisões. Em Python, proponha uma expressão regular para localizar códigos no formato `CH-` seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código. Considere estes exemplos: positivos `CH-`2026, `CH`-1992, CH-1010; negativos `XCH-2048`, `CH-20480`, `CH-20A8`. Explique cada parte da regex, apresente uma versão legível com `re.VERBOSE` e sugira pelo menos três casos de borda. Não afirme que a solução está correta sem testá-la.

## Expressão regular proposta

```python
import re

padrao = re.compile(r'(?<![^\W_])CH-[0-9]{4}(?![^\W_])')
```

## Os testes executados

```python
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
```

## Diagnostico

O código gerado pela IA conseguiu criar uma expressão regular adequada para localizar os códigos no formato definido.

## Revisão da solução proposta

### Os limites do identificador estão especificados com clareza?

Sim, os limites do identificador estão especificados na expressão regular por meio de dois mecanismos:
- Antes do identificador: (?<![^\W_]) — impede que exista uma letra ou algarismo imediatamente antes de CH-.
- Depois do identificador: (?![^\W_]) — impede que exista uma letra ou algarismo imediatamente depois dos quatro algarismos.

### Os exemplos negativos são rejeitados?

Sim. Como podemos ver no terminal, após o código ser executado:
```bash
CH-2026: True (esperado: True)
CH-1992: True (esperado: True)
CH-1010: True (esperado: True)
XCH-2048: False (esperado: False)
CH-20480: False (esperado: False)
CH-20A8: False (esperado: False)
```

### Há uma forma mais simples de resolver com str methods?

Sim, como veremos adiante.

### A regex pode ser lida e mantida por outra pessoa?

Sim. Principalmente devido ao uso do re.VERBOSE

### O padrão e o tamanho da entrada são controlados? Há motivo para se preocupar com backtracking excessivo?

A expressão regular apresenta baixo risco de backtracking excessivo, pois utiliza operações simples e quantificadores limitados.

Entretanto, o tamanho da entrada não é controlado pela regex. Por isso, quando o texto vier de fontes externas, é recomendável estabelecer um limite de tamanho para evitar consumo desnecessário de memória e processamento.

### Solução com str methods

```python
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
```