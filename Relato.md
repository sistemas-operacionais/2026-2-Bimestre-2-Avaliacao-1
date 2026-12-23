# Engenharia de prompts e expressões regulares em Python

**Disciplina:** Sistemas Operacionais  
**Professor:** L. A. Minora  
**Estudante:** Loíde Barros Fragoso

## Introdução

Nesta atividade, trabalhei com expressões regulares em Python para encontrar códigos de chamados em um texto. Utilizei o ChatGPT como apoio para preparar uma primeira proposta, identificar uma falha e revisar a solução.

O trabalho foi realizado individualmente.

## 1. Requisitos

O código deve começar com `CH-` e ter exatamente quatro algarismos ASCII, de `0` a `9`.

Não pode haver letras ou algarismos imediatamente antes ou depois dele. Considerei que letras acentuadas também devem impedir a correspondência. Espaços, pontuação e sublinhado podem separar os códigos.

| Entrada | Deve aceitar? |
|---|---|
| `CH-2048` | Sim |
| `(CH-0007)` | Sim |
| `CH-9999` | Sim |
| `XCH-2048` | Não |
| `CH-20480` | Não |
| `CH-20A8` | Não |
| `éCH-2048` | Não |

## 2. Primeira proposta

O pedido inicial pode ser resumido assim:

> Crie uma regex em Python para encontrar códigos com CH- e exatamente quatro algarismos ASCII. Não aceite letras ou algarismos imediatamente antes ou depois. Explique o padrão e use re.VERBOSE.

A primeira hipótese, também apresentada no enunciado, foi:

```python
import re

padrao_inicial = re.compile(r"""
    (?<![A-Za-z0-9])
    CH-
    [0-9]{4}
    (?![A-Za-z0-9])
""", re.VERBOSE)
```

Ela atende aos exemplos básicos, mas apresenta um problema com letras acentuadas.

## 3. Falha encontrada

Para a entrada:

```text
éCH-2048
```

A primeira regex retorna:

```text
['CH-2048']
```

O esperado era:

```text
[]
```

Isso acontece porque `[A-Za-z0-9]` não inclui letras como `é` e `ç`. Assim, a regex aceita o código mesmo quando ele está imediatamente junto de uma letra.

## 4. Refinamento da solução

O pedido de correção pode ser resumido assim:

> A regex aceita CH-2048 dentro de "éCH-2048", mas deveria rejeitar. Corrija os limites para considerar letras e algarismos Unicode. Mantenha os quatro algarismos do código restritos a ASCII e permita sublinhado como separador.

A versão corrigida ficou:

```python
padrao = re.compile(r"""
    (?<![^\W_])  # Não pode haver letra ou algarismo antes
    CH-          # Prefixo obrigatório
    [0-9]{4}     # Quatro algarismos de 0 a 9
    (?![^\W_])   # Não pode haver letra ou algarismo depois
""", re.VERBOSE)
```

Cada parte tem uma função:

| Trecho | O que faz |
|---|---|
| `(?<!...)` | Verifica o caractere anterior sem incluí-lo no resultado |
| `[^\W_]` | Representa caracteres alfanuméricos Unicode, excluindo o sublinhado |
| `CH-` | Exige o prefixo em maiúsculas |
| `[0-9]{4}` | Exige exatamente quatro algarismos ASCII |
| `(?!...)` | Verifica o caractere seguinte sem incluí-lo no resultado |
| `re.VERBOSE` | Permite organizar a regex com espaços e comentários |

Os limites foram alterados, mas o formato interno do código continuou igual.

## 5. Código e testes

O código abaixo mostra a falha inicial e verifica a versão corrigida. Ele pode ser salvo como `testar_regex.py`.

```python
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
```

### Como executar

Com Python 3 instalado, abra o PowerShell na pasta do arquivo e execute:

```powershell
python testar_regex.py
```

No Windows, também pode ser utilizado:

```powershell
py testar_regex.py
```

Não é preciso instalar bibliotecas adicionais, pois `re` faz parte da biblioteca padrão do Python.

### Resultados

Os 24 casos da versão final e os dois da extensão foram verificados pelo ChatGPT em um ambiente Python e passaram.

A saída esperada do código completo é:

```text
Falha da primeira proposta:
['CH-2048']
Esperado: []
Versão final: 24 testes passaram.
Extensão: 2 testes passaram.
```

Os testes incluem texto vazio, códigos no início e no fim, pontuação, repetições, quebras de linha, letras acentuadas e algarismos que não são ASCII.

## 6. Extensão escolhida

Escolhi acrescentar o prefixo `INC`, além de `CH`.

O trecho:

```python
(?:CH|INC)
```

permite as duas opções. O grupo não capturante `(?:...)` mantém o retorno dos códigos completos no `findall`.

Os dois testes adicionais verificam a aceitação dos prefixos e a rejeição de correspondências parciais.

## 7. Limites e cuidados

A regex verifica o formato do código, mas não confirma se o chamado realmente existe.

O padrão não possui repetições aninhadas, evitando uma fonte comum de backtracking excessivo. Não foi feita uma medição de desempenho.

Acentos representados como caracteres separados, chamados de marcas combinantes, precisariam de uma definição adicional e de novos testes.

Para verificar apenas um código isolado, também seria possível usar operações de string. Para formatos estruturados, como JSON ou HTML aninhado, o mais adequado é utilizar um parser.

Todos os dados dos testes são fictícios.

## 8. Uso de inteligência artificial

Utilizei o ChatGPT como apoio para organizar os requisitos, revisar a regex, preparar os testes e escrever o relato. Os prompts apresentados são resumos dos pedidos, não transcrições literais.

A execução dos testes mencionada neste relato foi realizada pela ferramenta em um ambiente Python.

O trabalho foi individual, sem revisão por outra dupla.

## Conclusão

A principal conclusão foi que uma regex funcionar nos primeiros exemplos não significa que esteja correta em todos os casos.

O teste com letras acentuadas mostrou uma falha na primeira hipótese. Depois da alteração, os testes verificaram se a correção resolveu o problema sem prejudicar os casos anteriores.

A atividade mostrou a importância de definir os requisitos, testar as respostas da IA e entender os limites da solução.
