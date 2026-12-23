# Engenharia de Prompts e Expressões Regulares em Python
## Integrantes: Pedro Messias e Paulo Cesar

## 1. Introdução

Esta atividade tem como objetivo aplicar técnicas de engenharia de prompts no desenvolvimento, teste e refinamento de expressões regulares utilizando a linguagem Python.

O desenvolvimento foi realizado com o auxílio de inteligência artificial, seguindo um processo iterativo de elaboração de prompts, geração de hipóteses, execução de testes, identificação de falhas e refinamento das soluções propostas.

A atividade busca demonstrar que as respostas geradas por ferramentas de inteligência artificial devem ser consideradas hipóteses que necessitam de verificação, e não soluções automaticamente corretas.

## 2. Especificação do problema

O problema proposto consiste em desenvolver uma expressão regular capaz de extrair identificadores de chamados presentes em um texto.

Os identificadores devem atender aos seguintes requisitos:

- Possuir obrigatoriamente o prefixo `CH-`.
- Possuir exatamente quatro algarismos ASCII após o prefixo.
- Não possuir letras ou caracteres numéricos imediatamente antes ou depois do identificador.
- Permitir a extração de múltiplos identificadores de um mesmo texto.
- Permitir espaços e sinais de pontuação como delimitadores.

### Exemplos positivos

| Entrada | Resultado esperado |
|---|---|
| `Chamado CH-1234 aberto.` | `['CH-1234']` |
| `(CH-0042)` | `['CH-0042']` |
| `CH-1000 e CH-2000` | `['CH-1000', 'CH-2000']` |

### Exemplos negativos

| Entrada | Resultado esperado |
|---|---|
| `XCH-1234` | `[]` |
| `CH-12345` | `[]` |
| `CH-12A4` | `[]` |
| `CH-1234B` | `[]` |
| `CH-123` | `[]` |
| `ch-1234` | `[]` |

## 3. Primeira iteração — Hipótese inicial

### 3.1. Prompt inicial

Para a primeira iteração, foi elaborado um prompt simples, especificando o formato básico dos identificadores, mas sem detalhar todas as restrições de adjacência.

> Crie uma expressão regular em Python, utilizando o módulo re, capaz de extrair de um texto todos os identificadores de chamados que começam com o prefixo CH- seguido de exatamente quatro algarismos.

### 3.2. Solução apresentada pela IA

A expressão regular sugerida foi:

```regex
CH-[0-9]{4}
```

A implementação em Python foi realizada da seguinte maneira:

```python
import re

PADRAO = re.compile(r"CH-[0-9]{4}")


def extrair_chamados(texto):
    return PADRAO.findall(texto)
```

A expressão regular é composta pelos seguintes elementos:

- `CH-`: representa o prefixo obrigatório do identificador.
- `[0-9]`: representa um algarismo ASCII entre zero e nove.
- `{4}`: determina que o elemento anterior deve ocorrer exatamente quatro vezes.
- `re.compile()`: compila a expressão regular para reutilização.
- `findall()`: retorna todas as correspondências encontradas no texto.

O código completo está disponível em [hipotese_inicial.py](src/hipotese_inicial.py).

### 3.3. Testes executados

Foram desenvolvidos dez casos de teste para verificar o comportamento da expressão regular inicial.

A comparação entre os resultados esperados e obtidos foi realizada utilizando a instrução `assert`. O tratamento de exceções com `try/except` permitiu que todos os testes fossem executados, mesmo quando algum deles apresentasse falha.

| Teste | Entrada | Esperado | Obtido | Resultado |
|---|---|---|---|---|
| 1 | `Chamado CH-1234 aberto.` | `['CH-1234']` | `['CH-1234']` | Aprovado |
| 2 | `(CH-0042)` | `['CH-0042']` | `['CH-0042']` | Aprovado |
| 3 | `CH-1000 e CH-2000` | `['CH-1000', 'CH-2000']` | `['CH-1000', 'CH-2000']` | Aprovado |
| 4 | `XCH-1234` | `[]` | `['CH-1234']` | Reprovado |
| 5 | `CH-12345` | `[]` | `['CH-1234']` | Reprovado |
| 6 | `CH-12A4` | `[]` | `[]` | Aprovado |
| 7 | `CH-1234B` | `[]` | `['CH-1234']` | Reprovado |
| 8 | `CH-123` | `[]` | `[]` | Aprovado |
| 9 | `ch-1234` | `[]` | `[]` | Aprovado |
| 10 | String vazia | `[]` | `[]` | Aprovado |

### 3.4. Resultado da execução

O código foi executado através do seguinte comando:

```bash
python src/hipotese_inicial.py
```

Resultado obtido:

```text
=== RESULTADO FINAL ===
Total de testes: 10
Aprovados: 7
Reprovados: 3
```

<!-- Inserir imagem da execução da hipótese inicial, caso disponível. -->

### 3.5. Diagnóstico das falhas

A execução demonstrou que a expressão regular inicial apresentou três falsos positivos.

- **Teste 4 — `XCH-1234`:** a expressão regular não verifica a existência de uma letra imediatamente antes do identificador.
- **Teste 5 — `CH-12345`:** a expressão regular identifica os quatro primeiros algarismos, ignorando o quinto algarismo.
- **Teste 7 — `CH-1234B`:** a expressão regular não verifica a existência de uma letra imediatamente após o identificador.

Embora a expressão regular identifique corretamente o formato básico dos chamados, ela permite correspondências parciais dentro de sequências maiores.

Essas falhas demonstram que o prompt inicial não especificava todas as restrições necessárias para resolver o problema.

## 4. Segunda iteração — Refinamento da solução

### 4.1. Prompt de refinamento

Com base nos resultados obtidos, foi elaborado um novo prompt contendo os contraexemplos identificados e requisitos mais detalhados.

> A expressão regular CH-[0-9]{4}, desenvolvida anteriormente em Python, apresentou falsos positivos durante os testes. As entradas XCH-1234, CH-12345 e CH-1234B retornaram incorretamente o identificador CH-1234.
>
> Refine a expressão regular utilizando o módulo re do Python e respeitando os seguintes requisitos:
>
> - Prefixo obrigatório CH-.
> - Exatamente quatro algarismos ASCII.
> - Nenhuma letra ou caractere numérico imediatamente antes ou depois do identificador, incluindo caracteres Unicode.
> - Permitir espaços, pontuação e sublinhados como delimitadores.
> - Permitir a extração de múltiplos identificadores de um mesmo texto.
> - Utilizar lookahead, lookbehind e re.VERBOSE.
>
> Apresente a expressão regular corrigida e explique brevemente seu funcionamento.

### 4.2. Solução refinada

A nova expressão regular foi implementada da seguinte maneira:

```python
import re

PADRAO = re.compile(r"""
    (?<![^\W_])
    CH-
    [0-9]{4}
    (?![^\W_])
""", re.VERBOSE)


def extrair_chamados(texto):
    return PADRAO.findall(texto)
```

O código completo está disponível em [solucao_final.py](src/solucao_final.py).

### 4.3. Explicação da expressão regular

| Componente | Funcionalidade |
|---|---|
| `(?<![^\W_])` | Lookbehind negativo que impede a existência de um caractere alfanumérico imediatamente antes do identificador. |
| `CH-` | Define o prefixo obrigatório. |
| `[0-9]{4}` | Determina a presença de exatamente quatro algarismos ASCII. |
| `(?![^\W_])` | Lookahead negativo que impede a existência de um caractere alfanumérico imediatamente após o identificador. |
| `re.VERBOSE` | Permite organizar a expressão regular em múltiplas linhas, facilitando sua leitura e manutenção. |

A classe de caracteres `\w`, no Python, contempla caracteres alfanuméricos Unicode e o sublinhado. A classe `[^\W_]` representa os caracteres alfanuméricos, excluindo o sublinhado.

Essa abordagem permite rejeitar letras acentuadas e outros caracteres alfanuméricos Unicode adjacentes ao identificador.

Foi adotada a decisão de permitir sublinhados como delimitadores, considerando que a especificação original restringe a presença de letras e algarismos adjacentes.

### 4.4. Testes adicionais

Além dos dez testes originais, foram acrescentados dez novos casos para verificar o comportamento da solução em situações mais específicas.

| Teste | Entrada | Resultado esperado | Resultado |
|---|---|---|---|
| 11 | `ÁCH-1234` | `[]` | Aprovado |
| 12 | `CH-1234ç` | `[]` | Aprovado |
| 13 | `9CH-1234` | `[]` | Aprovado |
| 14 | `CH-１２３４` | `[]` | Aprovado |
| 15 | `_CH-1234_` | `['CH-1234']` | Aprovado |
| 16 | `CH-1234,CH-5678` | `['CH-1234', 'CH-5678']` | Aprovado |
| 17 | `CH-0000` | `['CH-0000']` | Aprovado |
| 18 | `CH-9999` | `['CH-9999']` | Aprovado |
| 19 | `CH-1234²` | `[]` | Aprovado |
| 20 | `中CH-1234` | `[]` | Aprovado |

Os testes adicionais verificam caracteres Unicode, letras acentuadas, algarismos não ASCII, delimitadores, valores extremos e múltiplas correspondências.

### 4.5. Resultado da execução

O código refinado foi executado através do seguinte comando:

```bash
python src/solucao_final.py
```

Resultado obtido:

```text
=== RESULTADO FINAL ===
Total de testes: 20
Aprovados: 20
Reprovados: 0
```

<!-- Inserir imagem da execução da solução refinada, caso disponível. -->

A solução refinada corrigiu os três falsos positivos identificados anteriormente, preservou o comportamento correto dos demais testes originais e apresentou os resultados esperados em todos os novos casos avaliados.

### 4.6. Comparação entre as soluções

| Critério | Hipótese inicial | Solução refinada |
|---|---|---|
| Testes executados | 10 | 20 |
| Testes aprovados | 7 | 20 |
| Testes reprovados | 3 | 0 |
| Taxa de aprovação | 70% | 100% |
| Verificação de caracteres adjacentes | Não | Sim |
| Tratamento de adjacência Unicode | Não | Sim |
| Utilização de lookarounds | Não | Sim |
| Utilização de `re.VERBOSE` | Não | Sim |

A comparação demonstra a importância de fornecer informações detalhadas à inteligência artificial, principalmente quando existem resultados incorretos que podem ser utilizados como evidências durante o refinamento.

## 5. Desafio de extensão

### 5.1. Objetivo

Como desafio de extensão, foi escolhida a ampliação da expressão regular para permitir a extração de identificadores com múltiplos prefixos.

Foram definidos três tipos de identificadores:

| Prefixo | Significado |
|---|---|
| `CH-` | Chamado |
| `IN-` | Incidente |
| `RQ-` | Requisição |

As demais restrições estabelecidas na solução refinada foram preservadas.

### 5.2. Prompt de extensão

> Amplie a expressão regular desenvolvida anteriormente para permitir a extração de identificadores com três prefixos distintos: CH-, IN- e RQ-.
>
> Preserve as restrições da solução anterior: exatamente quatro algarismos ASCII, ausência de caracteres alfanuméricos Unicode imediatamente antes ou depois do identificador e permissão de sublinhados como delimitadores.
>
> Utilize o módulo re do Python, lookahead, lookbehind, re.VERBOSE e um grupo de não captura para representar os prefixos alternativos. A solução deve permitir a extração de múltiplos identificadores de um mesmo texto.

### 5.3. Implementação

```python
import re

PADRAO = re.compile(r"""
    (?<![^\W_])
    (?:CH|IN|RQ)-
    [0-9]{4}
    (?![^\W_])
""", re.VERBOSE)


def extrair_identificadores(texto):
    return PADRAO.findall(texto)
```

O código completo está disponível em [extensao.py](src/extensao.py).

A principal alteração foi a substituição do prefixo fixo `CH-` pelo grupo de não captura:

```regex
(?:CH|IN|RQ)-
```

O operador `|` permite representar alternativas dentro da expressão regular, enquanto o grupo de não captura `(?:...)` possibilita agrupar essas alternativas sem modificar o comportamento de retorno do método `findall()`.

Dessa forma, a função continua retornando os identificadores completos.

### 5.4. Testes executados

| Teste | Entrada | Resultado esperado | Resultado |
|---|---|---|---|
| 1 | `Chamado CH-1234 aberto.` | `['CH-1234']` | Aprovado |
| 2 | `Incidente IN-5678 registrado.` | `['IN-5678']` | Aprovado |
| 3 | `Requisição RQ-0042 recebida.` | `['RQ-0042']` | Aprovado |
| 4 | `CH-1234, IN-5678 e RQ-0042` | `['CH-1234', 'IN-5678', 'RQ-0042']` | Aprovado |
| 5 | `AB-1234` | `[]` | Aprovado |
| 6 | `XIN-1234` | `[]` | Aprovado |
| 7 | `RQ-12345` | `[]` | Aprovado |
| 8 | `CH-1234B` | `[]` | Aprovado |
| 9 | `IN-12A4` | `[]` | Aprovado |
| 10 | `ÁRQ-1234` | `[]` | Aprovado |
| 11 | `IN-1234ç` | `[]` | Aprovado |
| 12 | `RQ-１２３４` | `[]` | Aprovado |
| 13 | `_IN-1234_` | `['IN-1234']` | Aprovado |
| 14 | `(RQ-0000)` | `['RQ-0000']` | Aprovado |
| 15 | `in-1234` | `[]` | Aprovado |
| 16 | `CH-1234, AB-5678 e RQ-9999` | `['CH-1234', 'RQ-9999']` | Aprovado |
| 17 | String vazia | `[]` | Aprovado |

### 5.5. Resultado da execução

A extensão foi executada através do seguinte comando:

```bash
python src/extensao.py
```

Resultado obtido:

```text
=== RESULTADO FINAL ===
Total de testes: 17
Aprovados: 17
Reprovados: 0
```

<!-- Inserir imagem da execução do desafio de extensão, caso disponível. -->

Os resultados demonstram que a expressão regular conseguiu incorporar novos prefixos sem comprometer as restrições estabelecidas anteriormente nos casos avaliados.

## 6. Análise de desempenho, riscos e limitações

### 6.1. Desempenho e backtracking

O backtracking é um mecanismo utilizado por mecanismos de expressões regulares para reconsiderar possibilidades durante a busca por uma correspondência.

Expressões regulares excessivamente complexas, principalmente aquelas que possuem quantificadores aninhados e alternativas ambíguas, podem apresentar problemas de desempenho e possibilitar ataques conhecidos como ReDoS (Regular Expression Denial of Service).

As expressões regulares desenvolvidas nesta atividade apresentam características que reduzem esse risco:

- Utilização de quantificadores de tamanho fixo.
- Ausência de quantificadores aninhados.
- Utilização de lookarounds de largura fixa.
- Prefixos curtos e previamente definidos.
- Ausência de repetições ilimitadas e ambíguas.

Considerando a estrutura dos padrões desenvolvidos, espera-se um crescimento aproximadamente linear do tempo de busca em relação ao tamanho do texto.

Não foram realizadas medições quantitativas de desempenho. Portanto, essa avaliação é baseada na análise estrutural das expressões regulares, e não em resultados de benchmarks.

### 6.2. Limitações da solução

Apesar dos resultados satisfatórios nos testes realizados, as expressões regulares desenvolvidas possuem algumas limitações:

- Os prefixos são sensíveis à diferenciação entre letras maiúsculas e minúsculas.
- São aceitos somente identificadores com quatro algarismos ASCII.
- A solução verifica apenas o formato dos identificadores, não sendo capaz de confirmar sua existência em um sistema ou banco de dados.
- A verificação de adjacência considera caracteres individuais, não contemplando necessariamente todas as combinações possíveis de caracteres Unicode.
- A aprovação nos testes realizados não garante a ausência de falhas em todas as entradas possíveis.

Algumas dessas limitações são consequências intencionais dos requisitos estabelecidos para a atividade.

### 6.3. Alternativas à utilização de expressões regulares

O problema também poderia ser resolvido utilizando métodos nativos de manipulação de strings do Python, como:

- `startswith()`: para verificar os prefixos.
- `isascii()`: para verificar a utilização de caracteres ASCII.
- `isdigit()`: para verificar a presença de algarismos.
- `isalnum()`: para verificar os caracteres adjacentes.
- `len()`: para verificar o tamanho dos identificadores.

Uma implementação alternativa poderia percorrer o texto, localizar os prefixos e verificar individualmente os algarismos e caracteres adjacentes.

Entretanto, essa abordagem exigiria uma lógica adicional para controlar as posições dos caracteres e extrair múltiplas correspondências.

Para o problema proposto, a utilização de expressões regulares permite representar as restrições de maneira mais compacta e centralizada.

Em situações que envolvam estruturas aninhadas, validação semântica ou regras de negócio mais complexas, outras ferramentas, como parsers e funções específicas de validação, podem ser mais adequadas.

## 7. Considerações finais

O desenvolvimento da atividade permitiu aplicar o processo iterativo de engenharia de prompts na criação e no refinamento de expressões regulares em Python.

A hipótese inicial apresentou três falsos positivos, demonstrando que uma descrição incompleta do problema pode resultar em soluções que não atendem integralmente aos requisitos estabelecidos.

A identificação dessas falhas possibilitou a elaboração de um prompt mais detalhado, utilizando exemplos concretos e restrições adicionais. A solução refinada foi aprovada em todos os vinte testes executados.

Posteriormente, o desafio de extensão demonstrou a possibilidade de ampliar a expressão regular para aceitar múltiplos prefixos, obtendo aprovação nos dezessete testes realizados.

