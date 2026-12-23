# Relatório - Engenharia de prompts e expressões regulares em Python

## Registro da interação com IA

Os prompts e as respostas abaixo registram a interação com o ChatGPT nesta conversa, usada para propor a hipótese inicial e analisar o contraexemplo. A execução dos programas e a conferência dos resultados foram feitas localmente; os resultados de teste não foram atribuídos à IA.

## Etapa A - Especificação e prompt inicial

O objetivo é localizar em textos códigos escritos como `CH-` seguido por quatro algarismos ASCII (`0` a `9`). O código não pode estar imediatamente colado a uma letra ou algarismo: isso impede extrair apenas parte de uma sequência maior. Pontuação pode delimitar o código. Exemplos válidos: `CH-2048`, `(CH-0007)` e `Chamado CH-1234 aberto`. Exemplos inválidos: `XCH-2048`, `CH-20480` e `CH-20A8`.

**Prompt inicial utilizado:**

> Em Python, proponha uma expressão regular para localizar `CH-` seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais se houver letra ou algarismo imediatamente antes ou depois do código. Considere como positivos `CH-2048`, `(CH-0007)` e `Chamado CH-1234 aberto`, e como negativos `XCH-2048`, `CH-20480` e `CH-20A8`. Explique a expressão, mostre uma versão `re.VERBOSE` e sugira bordas para teste. Não declare que está correta sem evidências.

**Resposta da IA à hipótese inicial:** uma proposta é `(?<![A-Za-z0-9])CH-[0-9]{4}(?![A-Za-z0-9])`. O lookbehind impede que o início seja precedido por letra ASCII ou algarismo; `[0-9]{4}` exige quatro algarismos ASCII; o lookahead impede uma letra ASCII ou algarismo após o código. A forma legível distribui essas partes em linhas sob `re.VERBOSE`. A hipótese cobre os exemplos iniciais, mas deixa aberta a interpretação de “letra”: letras acentuadas não estão em `[A-Za-z]`.

## Etapa B — Implementação e testes

`main.py` compila a expressão com `re.compile(..., re.VERBOSE)` e expõe `localizar_chamados`, que usa `re.findall()`. `testes.py` compara cada lista obtida com a lista esperada por meio de `assert`; a mensagem da asserção informa entrada, resultado e expectativa.

Casos adicionais incluem texto vazio, posição inicial e final, pontuação, repetição, sequências maiores, letras acentuadas, sublinhado e algarismos Unicode fullwidth. A execução após o refinamento produziu: `OK: 17 casos passaram.` Comandos: `python testes.py`; para ver um exemplo de uso, `python main.py`.

## Etapa C - Diagnóstico e refinamento

**Ambiguidade investigada:** o prompt inicial dizia “letras”, sem restringir a ASCII. O padrão inicial só considera letras ASCII.

| Entrada     | Resultado da hipótese inicial | Esperado pela leitura Unicode de “letra” |
| ----------- | ------------------------------ | ------------------------------------------ |
| `éCH-1234` | `['CH-1234']`                  | `[]`                                       |

Executei a expressão inicial em Python com as entradas `\u00e9CH-1234` e `CH-1234\u00e7` (respectivamente, `éCH-1234` e `CH-1234ç`). Em ambos os casos obtive `['CH-1234']`, enquanto esperava `[]`, porque há uma letra acentuada imediatamente adjacente. Portanto, o contraexemplo foi executado e revela a lacuna entre o requisito amplo e a hipótese restrita. A implementação final define letras/algarismos adjacentes como caracteres Unicode alfanuméricos.

**Novo prompt de depuração utilizado:**

> A hipótese `(?<![A-Za-z0-9])CH-[0-9]{4}(?![A-Za-z0-9])` encontrou `CH-1234` na entrada `éCH-1234`; esperado: nenhuma correspondência, pois `é` é uma letra imediatamente anterior. Ajuste a regex Python para bloquear letras e algarismos Unicode antes e depois, mantendo `_` como delimitador permitido, mantendo os dígitos do código estritamente ASCII, e explique como verificar essa mudança.

**Diagnóstico da IA:** `[A-Za-z0-9]` é uma classe explícita ASCII; substituir indiscriminadamente por `\w` também bloquearia `_`, que não é letra nem algarismo no requisito. Em Python, `[^\W_]` representa caracteres de palavra Unicode exceto sublinhado; usar essa classe nos lookarounds captura letras e dígitos, sem alterar `[0-9]{4}`.

**Alteração aplicada:** `(?<![^\W_])CH-[0-9]{4}(?![^\W_])`, com comentários e espaços em `re.VERBOSE`. Os testes então cobrem `éCH-1234` e `CH-1234ç` como inválidos, `_CH-5678_` como válido, além dos casos anteriores. A execução de todos os 17 casos passou.

## Etapa D - Revisão e análise crítica

### Expressão final

```python
CHAMADO_RE = re.compile(r"""
    (?<![^\W_])  # não pode haver letra/algarismo Unicode imediatamente antes
    CH-
    [0-9]{4}     # exatamente quatro algarismos ASCII
    (?![^\W_])   # não pode haver letra/algarismo Unicode imediatamente depois
""", re.VERBOSE)
```

`re.compile()` cria um objeto reutilizável. `re.findall()` retorna todas as ocorrências, na ordem. `(?<!...)` é lookbehind negativo de largura fixa; `(?!...)` é lookahead negativo. Dentro deles, `[ ^\W_ ]` sem espaços equivale a caractere Unicode de palavra exceto `_`; em Python, `\w` inclui letras e dígitos Unicode, além de sublinhado. `[0-9]`, ao contrário de `\d`, mantém o requisito ASCII explícito. `re.VERBOSE` ignora espaços e permite comentários fora de classes.

### Quantificadores e lookarounds

Quantificadores gulosos tentam consumir o máximo possível; não gulosos acrescentam `?` e tentam o mínimo. Exemplo executável conceitual: `re.findall(r'<.*>', '<a><b>')` retorna `['<a><b>']`, enquanto `re.findall(r'<.*?>', '<a><b>')` retorna `['<a>', '<b>']`. A escolha depende da estrutura pretendida.

Lookahead positivo `(?=...)` exige uma condição adiante sem consumir texto: `re.findall(r'\w+(?=,)', 'ana,bia')` resulta `['ana']`. Lookahead negativo `(?!...)` exige que a condição não ocorra: `re.findall(r'CH-[0-9]{4}(?![0-9])', 'CH-1234 CH-12345')` encontra apenas `CH-1234`. Lookbehind positivo `(?<=...)` exige contexto anterior: `re.findall(r'(?<=R\$)\d+', 'R$25')` retorna `['25']`. Lookbehind negativo `(?<!...)` no início do alvo impede um contexto: `re.findall(r'(?<!X)CH-[0-9]{4}', 'XCH-1234 CH-5678')` retorna `['CH-5678']`. A implementação usa lookarounds negativos nos dois limites.

### Precisão, custo e limites

Falso positivo é aceitar trecho que não deveria ser código, falso negativo é rejeitar código válido. Os casos de fronteira e os testes explícitos reduzem esses riscos para a regra especificada, mas não provam correção para qualquer texto. Nesta expressão, as repetições são limitadas e não há grupos aninhados ambíguos, então não se espera backtracking excessivo. Em padrões com quantificadores aninhados ou alternativas sobrepostas, entradas maliciosas podem causar crescimento exponencial de tentativas (ReDoS); padrões devem ser simples e entradas não confiáveis devem ser consideradas.

Regex é adequada para esse formato curto e regular. Não é indicada para analisar HTML com aninhamento arbitrário: a profundidade e a correspondência de tags exigem memória estrutural e regras de parsing, enquanto regex plana não valida de modo geral o aninhamento. Um parser HTML acompanha a estrutura e trata regras específicas do formato.

Uma alternativa com métodos de string poderia dividir o texto por caracteres que não sejam alfanuméricos Unicode e verificar cada token com `startswith('CH-')`, comprimento 7 e `all('0' <= c <= '9' for c in token[3:])`. Isso pode ser mais explícito para uma regra fixa, mas requer cuidar da tokenização e pontuação. Regex expressa os limites e a forma em um só padrão; métodos de strings são uma boa opção quando a regra é pequena e a clareza procedural importa mais.

## Referências de execução

- `main.py`: expressão final e função de busca.
- `testes.py`: 17 casos automatizados reproduzíveis.
- Resultado executado: `OK: 17 casos passaram.`
- Registro: prompts e respostas são da interação com o ChatGPT nesta conversa; saídas de execução foram obtidas localmente.

