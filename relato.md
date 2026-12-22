# Relato da atividade — Engenharia de prompts e expressões regulares

**Disciplina:** Sistemas Operacionais  
**Atividade:** Engenharia de prompts e expressões regulares em Python  
**Repositório:** [2026-2-Bimestre-2-Avaliacao-1](https://github.com/Caioxx08/2026-2-Bimestre-2-Avaliacao-1)

## 1. Objetivo

A atividade consistiu em construir uma expressão regular para localizar códigos de chamados no formato \`CH-\` seguido de exatamente quatro algarismos ASCII. O processo foi organizado em ciclos de formulação do prompt, implementação, teste, diagnóstico e refinamento. A resposta gerada por IA foi tratada como hipótese e conferida com testes automatizados.

## 2. Requisitos e exemplos

O código deve:
- começar exatamente com o prefixo \`CH-\`;
- conter quatro algarismos ASCII de \`0\` a \`9\`;
- não estar imediatamente unido a uma letra ou número antes ou depois;
- permitir pontuação e espaços ao redor;
- encontrar mais de um código no mesmo texto;
- rejeitar correspondências parciais.

| Entrada | Resultado esperado |
|---|---|
| \`CH-2048\` | \`CH-2048\` |
| \`(CH-0007)\` | \`CH-0007\` |
| \`XCH-2048\` | nenhum código |
| \`CH-20480\` | nenhum código |
| \`CH-20A8\` | nenhum código |
| \`ÁCH-2048\` | nenhum código |
| \`CH-2048é\` | nenhum código |
| \`CH-1234 e CH-5678\` | os dois códigos |

## 3. Prompt inicial

> Em Python, crie uma expressão regular para localizar identificadores no formato CH- seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código. Considere exemplos válidos como CH-2048 e (CH-0007), e inválidos como XCH-2048, CH-20480 e CH-20A8. Explique a expressão, apresente uma versão com re.VERBOSE e sugira casos de borda. Não considere a solução correta sem testar.

## 4. Primeira hipótese e contraexemplos

Uma primeira hipótese simples seria:

\`\`\`python
import re
padrao_inicial = re.compile(r"CH-\d{4}")
\`\`\`

Ela parece funcionar nos exemplos positivos mais simples, mas não verifica os limites do identificador e \`\\d\` aceita algarismos Unicode por padrão no Python.

Foram identificados contraexemplos:
- Em \`XCH-2048\`, a expressão encontra \`CH-2048\` dentro de uma sequência maior.
- Em \`CH-20480\`, encontra os quatro primeiros algarismos, embora o código tenha cinco.
- Em \`CH-１２３４\`, \`\\d\` pode aceitar algarismos Unicode, contrariando a exigência de ASCII.

## 5. Prompt de refinamento

> A hipótese anterior foi \`CH-\d{4}\`. Ela encontrou CH-2048 dentro de XCH-2048 e encontrou uma parte de CH-20480. Também precisamos garantir que os quatro algarismos sejam ASCII. Ajuste a expressão para verificar o caractere imediatamente anterior e posterior sem incluí-los na correspondência. Considere letras Unicode nos limites, mantenha pontuação e underscore como separadores permitidos e apresente testes que protejam os comportamentos anteriores.

## 6. Solução final

O padrão final usa lookbehind negativo e lookahead negativo para impedir que o código esteja colado a uma letra ou número. O trecho \`[^\W_]\` representa caracteres alfanuméricos Unicode, excluindo underscore; já \`[0-9]{4}\` restringe os quatro dígitos ao conjunto ASCII.

\`\`\`python
import re

PADRAO_CHAMADO = re.compile(
    r"""
    (?<![^\W_])  # antes não pode haver letra ou número Unicode
    CH-
    [0-9]{4}     # exatamente quatro algarismos ASCII
    (?![^\W_])   # depois não pode haver letra ou número Unicode
    """,
    re.VERBOSE,
)

def extrair_chamados(texto: str) -> list[str]:
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    return PADRAO_CHAMADO.findall(texto)
\`\`\`

### Explicação

- \`(?<![^\W_])\`: lookbehind negativo; impede que exista uma letra ou número imediatamente antes.
- \`CH-\`: exige o prefixo literal.
- \`[0-9]{4}\`: exige exatamente quatro dígitos ASCII.
- \`(?![^\W_])\`: lookahead negativo; impede que exista uma letra ou número imediatamente depois.
- \`re.VERBOSE\`: permite organizar o padrão em linhas e adicionar comentários.

O underscore é aceito como separador porque o requisito proíbe letras e números adjacentes, não sublinhados. Pontuação também pode aparecer ao redor do código.

## 7. Testes e resultados

Foram preparados testes automatizados em \`tests/test_regex_chamados.py\`, cobrindo códigos válidos, códigos inválidos, múltiplas ocorrências, texto vazio, pontuação, underscore, letras acentuadas e tipo de entrada incorreto.

A expressão final foi verificada em 12 cenários de entrada, e todos produziram os resultados esperados. Os testes unitários podem ser executados na raiz do repositório com:

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

## 8. Limitações e alternativas

A expressão resolve uma regra de formato específica, mas não verifica se o chamado existe em um sistema nem se está autorizado. Essas validações dependem de lógica da aplicação ou consulta a uma base de dados.

Para tarefas simples de prefixo ou separação de texto, métodos como \`startswith\`, \`split\` e \`replace\` podem ser mais claros. Para estruturas aninhadas, como HTML, deve-se utilizar um parser. Também é importante controlar o tamanho das entradas e evitar expressões excessivamente complexas que possam causar backtracking custoso.

## 9. Uso de inteligência artificial

Foi utilizada uma ferramenta de IA generativa como apoio para formular a expressão regular, discutir casos de borda e revisar a implementação. A solução foi conferida com exemplos e testes automatizados; a IA foi tratada como apoio, e não como garantia de correção. Nenhum dado pessoal ou registro real foi utilizado.

## 10. Conclusão

A atividade demonstrou que uma expressão regular aparentemente simples pode apresentar falhas quando não considera os limites das correspondências e os tipos de caracteres aceitos. O uso de exemplos negativos e testes reproduzíveis permitiu identificar problemas na hipótese inicial e construir uma solução mais precisa, legível e adequada aos requisitos.
